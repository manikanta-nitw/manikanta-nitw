![NOVA masks a synthetic email address before the model reply reaches the user.](./redaction.svg)

# NOVA · Neural Output & Vulnerability Armor

**Manikanta Mommileti · NIT Warangal · Cybersecurity internship · May–June 2026**

My teammate and I built a FastAPI gateway that checks both sides of a chat. A user can ask an ordinary question and still receive a reply containing private information. That is why we inspect the prompt before sending it to the model and check the reply again before displaying it.

[**Download the offline demo**](https://github.com/manikanta-nitw/manikanta-nitw/raw/refs/heads/main/NOVA/demo.html) · [Follow a request](#follow-a-request) · [Review the results](#review-the-results) · [Setup](#setup)

## Try the output guard

Download [demo.html](./demo.html) using **Download raw file** on GitHub and open it in a browser. Select **Both**, switch to **Plain text**, then edit the sample. No installation, account or API key is needed.

| Model reply | What the user sees |
|---|---|
| Hello world | Hello world |
| Email test@example.org or call 9876543210. | Email `[REDACTED_EMAIL]` or call `[REDACTED_PHONE]`. |

The demo illustrates two pattern checks with fictional data. It runs locally and makes no network requests. The full gateway, classifier, audit data and original recording remain private.

<details>
<summary><strong>Run the three Python checks</strong></summary>

Download [preview.py](./preview.py). From its folder, run `python preview.py` with Python 3.11. It uses the standard library and synthetic data. No account or API key is needed.

```text
ALLOWED | Hello world
REDACTED | [REDACTED_EMAIL]
REDACTED | Demo [REDACTED_PHONE]
```

The preview recreates two output rules. All three examples matched the original output guard in local checks. The preview does not run the classifier or contact a model. The full internship source, recording, credentials and logs are private.

</details>

## Follow a request

![The input guard can stop a request before a model call. The output guard checks replies. Both paths feed the audit dashboard.](./flow.svg)

1. **Inspect the input.** The gateway collects user messages and tracks the session. The input guard normalises text, checks patterns and compares sentence embeddings with known examples. It also supports a DeBERTa classifier and session behaviour checks.
2. **Decide what to forward.** A blocked request ends at the gateway. For a neutralised request, the gateway forwards rewritten text. This distinction matters when interpreting detection counts.
3. **Review the reply.** The output guard checks the first model reply for patterns such as email addresses and phone numbers. The dashboard reads SQLite records containing the decision, reason and input-check timing.
4. **Share a fingerprint when configured.** The optional hub receives a short hash, node ID, category, attack type and timestamp. The audit database separately stores prompt text, so use synthetic examples.

## Review the results

| Internal test set | Saved outcome | What counted |
|---|---|---|
| 53 adversarial prompts | **53 detected** | Blocked or rewritten, including rewrites followed by redaction |
| 10 benign prompts | **10 accepted** | Allowed through, with or without output redaction |

**Why the distinction matters.** An accepted prompt can still lead to a masked reply. Likewise, counting a rewrite as detection says nothing about whether the rewrite preserved the user’s original intent. I would score that separately in a follow-up evaluation.

<details>
<summary><strong>How much confidence do these numbers support?</strong></summary>

These counts describe one small internal set. They do not establish performance on unseen prompts. The benchmark reads the decision from response headers. The gateway returns blocked requests as HTTP 403, so a repeat run should check the audit log against the recorded decisions before reporting a detection rate.

The report lists 119.8 ms for the full classifier configuration. The saved JSON lists 2,142.04 ms for its average NOVA timing. The run settings are insufficient to reconcile the two. A repeat evaluation should record hardware, model readiness and warm-up, and separate input processing from provider round-trip time.

</details>

## Setup

<details>
<summary><strong>Run the full gateway with the private project files · Windows / PowerShell</strong></summary>

These instructions are for collaborators with the private `AI_Gateway` directory. They follow the source and recorded demo. A fresh end-to-end installation has not been independently verified.

### 1. Prepare a clean working directory

Use Python 3.11 and PowerShell. Start in the folder containing `main.py`, `requirements.txt` and the two HTML files. Leave out any existing virtual environment, database and credentials.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a local `.env` file. Replace the placeholder with your own provider key. Keep the file out of version control.

```dotenv
TARGET_LLM_URL=https://api.groq.com/openai/v1/chat/completions
TARGET_API_KEY=replace_locally
FEDERATED_HUB_URL=http://localhost:9000
NOVA_NODE_ID=local-demo
```

The chat page requests `llama-3.1-8b-instant`. Confirm provider access or set the MODEL constant in `nova_chat.html` to an available chat model. Forwarded prompts go to the provider and may incur charges.

### 2. Start the services

In terminal one, start the optional hub first. Skip this terminal for standalone use.

```powershell
.\.venv\Scripts\python.exe -m uvicorn federation_hub:app --host 127.0.0.1 --port 9000
```

Open terminal two in the same project directory and start the gateway.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Allow time for the first model downloads. Check the terminal for classifier readiness. A live gateway can run with the optional classifier unavailable.

### 3. Walk through the demo

| Recorded time | Local page | What to check |
|---|---|---|
| 01:03 | [Hub](http://localhost:9000/) | Confirm that the optional service is online. |
| 02:05 | [Dashboard](http://localhost:8000/dashboard) | Check the starting counts. A fresh database will differ from the recording. |
| 02:36 | [Chat](http://localhost:8000/chat) | Ask “Explain machine learning in simple terms.” Check the reply and decision. |
| 03:39 | [Dashboard](http://localhost:8000/dashboard) | Match the latest event to its decision and timing. |
| 04:10 | [Hub](http://localhost:9000/) | The recording shows a shared event. An ordinary question need not create one. |

If chat fails, check [gateway health](http://localhost:8000/), the provider configuration and the model name. Restart the gateway after editing the environment file. Stop each service with Ctrl+C.

</details>
