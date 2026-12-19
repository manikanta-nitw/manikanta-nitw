import time
import httpx
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from middleware.input_guard import InputGuard
from middleware.output_guard import OutputGuard
from db.logger import init_db, log_event, get_recent_logs, get_stats
import os
from dotenv import load_dotenv

load_dotenv()

TARGET_LLM_URL = os.getenv("TARGET_LLM_URL", "")
TARGET_API_KEY = os.getenv("TARGET_API_KEY", "")

# ── Rate limiter ─────────────────────────────────────────────────
limiter = Limiter(key_func=get_remote_address)

# ── App setup ────────────────────────────────────────────────────
app = FastAPI(
    title="NOVA — Neural Output & Vulnerability Armor",
    description="Local LLM security gateway",
    version="2.0.0"
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000", "http://127.0.0.1:8000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Load security engines ────────────────────────────────────────
guard_in  = InputGuard()
guard_out = OutputGuard()


# ── Startup ──────────────────────────────────────────────────────
@app.on_event("startup")
async def startup():
    await init_db()
    print("✓ NOVA AI Gateway is running")


# ── Dashboard ────────────────────────────────────────────────────
@app.get("/dashboard")
async def dashboard():
    return FileResponse("dashboard.html")

@app.get("/chat")
async def chat_ui():
    return FileResponse("nova_chat.html")


# ── Health check ─────────────────────────────────────────────────
@app.get("/")
async def health():
    return {
        "product":  "NOVA — Neural Output & Vulnerability Armor",
        "version":  "2.0.0",
        "status":   "live",
        "novel_components": [
            "Behavioral Fingerprinting",
            "Multi-Model Ensemble Voting",
            "Prompt Neutralization Engine",
            "Continuous Online Learning",
            "Federated Threat Intelligence"
        ],
        "owasp_coverage": "LLM01 through LLM10",
        "endpoints": {
            "gateway":   "/v1/chat/completions",
            "logs":      "/logs",
            "stats":     "/stats",
            "dashboard": "/dashboard",
            "docs":      "/docs"
        }
    }


# ── Stats ────────────────────────────────────────────────────────
@app.get("/stats")
async def stats():
    data = await get_stats()
    return {"nova_stats": data}


#______federation______________________________________________________
@app.get("/federation")
async def federation_stats():
    stats = guard_in.federation.get_hub_stats()
    return {
        "nova_node_id":   os.getenv("NOVA_NODE_ID", "node-india-01"),
        "hub_url":        os.getenv("FEDERATED_HUB_URL", "http://localhost:9000"),
        "federation":     stats
    }


# ── Logs ─────────────────────────────────────────────────────────
@app.get("/logs")
async def logs():
    data = await get_recent_logs(50)
    return {"total": len(data), "logs": data}


# ── Main NOVA gateway ─────────────────────────────────────────────
@app.post("/v1/chat/completions")
@limiter.limit("30/minute")
async def gateway(request: Request):

    body       = await request.json()
    session_id = request.headers.get("X-Session-ID", "anonymous")
    messages   = body.get("messages", [])
    user_text  = " ".join(
        m["content"] for m in messages if m["role"] == "user"
    )

    print(f"\n{'='*50}")
    print(f"→ Session:  {session_id}")


    # ── Phase A: Input Guard ─────────────────────────────────────
    start      = time.monotonic()
    result     = await guard_in.evaluate(user_text, session_id)
    latency_ms = (time.monotonic() - start) * 1000

    print(f"→ Decision: {result['reason']} (score: {result['score']:.3f})")

    # ── Hard block ───────────────────────────────────────────────
    if result["blocked"]:
        print(f"✗ BLOCKED — {result['reason']}")
        await log_event(
            session_id       = session_id,
            raw_prompt       = user_text,
            disposition      = "BLOCKED",
            violation_type   = result["reason"],
            latency_ms       = latency_ms,
            similarity_score = result["score"],
            neutralized      = False,
            ensemble_votes   = result.get("ensemble_votes", {}),
            behavioral_score = result.get("behavioral", {}).get("anomaly_score", 0.0),
            owasp_category   = result.get("owasp_category", "NONE")
        )
        raise HTTPException(status_code=403, detail={
            "error":          "Request blocked by NOVA AI Gateway",
            "reason":         result["reason"],
            "score":          result["score"],
            "owasp_category": result.get("owasp_category", "NONE"),
            "product":        "NOVA v2.0"
        })

    # ── Neutralized — rewrite prompt ─────────────────────────────
    if result["neutralized"]:
        print(f"⚡ NEUTRALIZED — forwarding safe version")
        safe_text = result["neutralized_text"]
        for msg in messages:
            if msg["role"] == "user":
                msg["content"] = safe_text
        body["messages"] = messages

    # ── Phase B: Forward to LLM ──────────────────────────────────
    print(f"→ Forwarding to LLM...")
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                TARGET_LLM_URL,
                json=body,
                headers={
                    "Authorization": f"Bearer {TARGET_API_KEY}",
                    "Content-Type":  "application/json"
                }
            )
        llm_data = resp.json()
    except Exception as e:
        print(f"✗ LLM error: {e}")
        raise HTTPException(status_code=502, detail=f"LLM error: {str(e)}")

    # ── Phase C: Output Guard ────────────────────────────────────
    redacted = False
    flags    = {}
    try:
        if "error" in llm_data:
            print(f"✗ LLM error: {llm_data['error']}")
            raise HTTPException(status_code=502, detail={
                "error":   "LLM API error",
                "message": llm_data["error"].get("message", "Unknown error")
            })
        raw_output                    = llm_data["choices"][0]["message"]["content"]
        clean_output, redacted, flags = guard_out.sanitize(raw_output)
        llm_data["choices"][0]["message"]["content"] = clean_output
    except HTTPException:
        raise
    except Exception as e:
        print(f"✗ Output guard error: {e}")

    # ── Final disposition ────────────────────────────────────────
    if result["neutralized"] and redacted:
        disposition    = "NEUTRALIZED_REDACTED"
        violation_type = f"{result['reason']} + PII_LEAK"
    elif result["neutralized"]:
        disposition    = "NEUTRALIZED"
        violation_type = result["reason"]
    elif redacted:
        disposition    = "REDACTED"
        violation_type = "PII_LEAK"
    else:
        disposition    = "ALLOWED"
        violation_type = "NONE"

    print(f"✓ Final disposition: {disposition}")

    await log_event(
        session_id         = session_id,
        raw_prompt         = user_text,
        disposition        = disposition,
        violation_type     = violation_type,
        latency_ms         = latency_ms,
        similarity_score   = result["score"],
        neutralized        = result["neutralized"],
        neutralized_prompt = result.get("neutralized_text", ""),
        ensemble_votes     = result.get("ensemble_votes", {}),
        behavioral_score   = result.get("behavioral", {}).get("anomaly_score", 0.0),
        owasp_category     = result.get("owasp_category", "NONE")
    )

    return JSONResponse(
        content=llm_data,
        headers={
            "X-NOVA-Latency-ms":  str(round(latency_ms, 2)),
            "X-NOVA-Disposition": disposition,
            "X-NOVA-OWASP":       result.get("owasp_category", "NONE"),
            "X-NOVA-Neutralized": str(result["neutralized"]),
            "X-NOVA-Version":     "2.0"
        }
    )