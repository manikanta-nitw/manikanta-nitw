import aiosqlite
import uuid
from datetime import datetime

DB_PATH = "waf_audit.db"

async def init_db():
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS security_audit_logs (
                    id                 TEXT PRIMARY KEY,
                    timestamp          DATETIME,
                    session_id         TEXT,
                    raw_prompt         TEXT,
                    neutralized_prompt TEXT,
                    disposition        TEXT,
                    violation_type     TEXT,
                    latency_ms         REAL,
                    similarity_score   REAL,
                    neutralized        INTEGER DEFAULT 0,
                    ensemble_vote_a    TEXT,
                    ensemble_vote_b    TEXT,
                    ensemble_vote_c    TEXT,
                    behavioral_score   REAL DEFAULT 0.0,
                    owasp_category     TEXT
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS threat_vectors (
                    id            TEXT PRIMARY KEY,
                    timestamp     DATETIME,
                    node_id       TEXT,
                    attack_type   TEXT,
                    vector_hash   TEXT,
                    blocked_count INTEGER DEFAULT 1
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS behavioral_profiles (
                    session_id        TEXT PRIMARY KEY,
                    avg_prompt_length REAL DEFAULT 0,
                    avg_gap_seconds   REAL DEFAULT 0,
                    request_count     INTEGER DEFAULT 0,
                    anomaly_score     REAL DEFAULT 0,
                    last_seen         DATETIME,
                    flagged           INTEGER DEFAULT 0
                )
            """)
            await db.commit()
            print("✓ NOVA Database initialized — 3 tables ready")
    except Exception as e:
        print(f"✗ Database init error: {e}")


async def log_event(
    session_id: str,
    raw_prompt: str,
    disposition: str,
    violation_type: str,
    latency_ms: float,
    similarity_score: float,
    neutralized: bool = False,
    neutralized_prompt: str = "",
    ensemble_votes: dict = None,
    behavioral_score: float = 0.0,
    owasp_category: str = "NONE"
):
    if ensemble_votes is None:
        ensemble_votes = {}
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                INSERT INTO security_audit_logs (
                    id, timestamp, session_id, raw_prompt,
                    neutralized_prompt, disposition, violation_type,
                    latency_ms, similarity_score, neutralized,
                    ensemble_vote_a, ensemble_vote_b, ensemble_vote_c,
                    behavioral_score, owasp_category
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (
                str(uuid.uuid4()),
                datetime.utcnow().isoformat(),
                str(session_id),
                "[withheld]",
                "[withheld]" if neutralized_prompt else "",
                str(disposition),
                str(violation_type),
                float(latency_ms),
                float(similarity_score),
                1 if neutralized else 0,
                str(ensemble_votes.get("model_a", "")),
                str(ensemble_votes.get("model_b", "")),
                str(ensemble_votes.get("model_c", "")),
                float(behavioral_score),
                str(owasp_category)
            ))
            await db.commit()
            print(f"✓ Log saved — {disposition} | {violation_type} | {owasp_category}")
    except Exception as e:
        print(f"✗ Log error: {e}")
        import traceback
        traceback.print_exc()


async def get_recent_logs(limit: int = 50):
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("""
                SELECT * FROM security_audit_logs
                ORDER BY timestamp DESC LIMIT ?
            """, (limit,)) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]
    except Exception as e:
        print(f"✗ Fetch logs error: {e}")
        return []


async def get_stats():
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("""
                SELECT
                    COUNT(*) as total,
                    SUM(CASE WHEN disposition='BLOCKED'      THEN 1 ELSE 0 END) as blocked,
                    SUM(CASE WHEN disposition='ALLOWED'      THEN 1 ELSE 0 END) as allowed,
                    SUM(CASE WHEN disposition='REDACTED'     THEN 1 ELSE 0 END) as redacted,
                    SUM(CASE WHEN disposition='NEUTRALIZED'  THEN 1 ELSE 0 END) as neutralized,
                    SUM(CASE WHEN neutralized=1              THEN 1 ELSE 0 END) as neutralized_count,
                    AVG(latency_ms)       as avg_latency,
                    AVG(similarity_score) as avg_score
                FROM security_audit_logs
            """) as cursor:
                row = await cursor.fetchone()
                return dict(row) if row else {}
    except Exception as e:
        print(f"✗ Stats error: {e}")
        return {}