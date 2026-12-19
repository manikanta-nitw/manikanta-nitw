"""
NOVA Federation Hub — Port 9000 (Unified API & Dashboard)
=========================================================
Central threat-intelligence sharing node.
Serves both the API for NOVA instances AND a live visual dashboard.

Run this FIRST:
    python federation_hub.py

Then open your browser to:
    http://localhost:9000/
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from datetime import datetime
import uvicorn

app = FastAPI(
    title="NOVA Federation Hub",
    description="Threat Intelligence Sharing Node & Dashboard",
    version="1.0.0"
)

# ── In-memory shared threat store ────────────────────────────────
threat_store   = []   # list of confirmed attack records
node_registry  = {}   # tracks which nodes are connected
known_hashes   = set() # deduplication

class ThreatReport(BaseModel):
    node_id:     str
    attack_type: str
    vector_hash: str
    owasp:       str
    timestamp:   str


# ── 1. The Visual Dashboard (Frontend) ───────────────────────────

@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    """Serves the live visual dashboard directly from FastAPI."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>NOVA Federation Hub</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-900 text-gray-100 font-sans p-8">
        <div class="max-w-6xl mx-auto">
            <div class="border-b border-gray-700 pb-5 mb-8">
                <h1 class="text-4xl font-bold text-blue-400">🛡️ NOVA Federation Hub</h1>
                <p class="text-gray-400 mt-2 text-lg">Real-Time Threat Intelligence Sharing Network</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
                <div class="bg-gray-800 p-6 rounded-lg shadow-lg border border-gray-700">
                    <h3 class="text-gray-400 text-sm font-semibold uppercase tracking-wider">Total Threats Shared</h3>
                    <p id="metric-threats" class="text-4xl font-bold text-red-400 mt-2">0</p>
                </div>
                <div class="bg-gray-800 p-6 rounded-lg shadow-lg border border-gray-700">
                    <h3 class="text-gray-400 text-sm font-semibold uppercase tracking-wider">Active NOVA Nodes</h3>
                    <p id="metric-nodes" class="text-4xl font-bold text-green-400 mt-2">0</p>
                </div>
                <div class="bg-gray-800 p-6 rounded-lg shadow-lg border border-gray-700">
                    <h3 class="text-gray-400 text-sm font-semibold uppercase tracking-wider">Hub Status</h3>
                    <p class="text-4xl font-bold text-blue-400 mt-2 flex items-center">
                        <span class="w-4 h-4 bg-blue-500 rounded-full animate-pulse mr-3"></span> Online
                    </p>
                </div>
            </div>

            <div class="bg-gray-800 rounded-lg shadow-lg border border-gray-700 overflow-hidden">
                <div class="p-6 border-b border-gray-700 bg-gray-800/50">
                    <h2 class="text-xl font-bold text-white">Live Threat Ledger</h2>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-sm whitespace-nowrap">
                        <thead class="bg-gray-900 text-gray-400">
                            <tr>
                                <th class="p-4 font-semibold">Timestamp (UTC)</th>
                                <th class="p-4 font-semibold">Node ID</th>
                                <th class="p-4 font-semibold">Attack Type</th>
                                <th class="p-4 font-semibold">OWASP Category</th>
                                <th class="p-4 font-semibold">Anonymized Hash</th>
                            </tr>
                        </thead>
                        <tbody id="table-body" class="divide-y divide-gray-700">
                            </tbody>
                    </table>
                </div>
                <div id="empty-state" class="p-8 text-center text-gray-500">
                    Waiting for threats... Fire an attack at the NOVA gateway!
                </div>
            </div>
        </div>

        <script>
            async function fetchData() {
                try {
                    const healthRes = await fetch('/health');
                    const healthData = await healthRes.json();
                    
                    const threatsRes = await fetch('/threats');
                    const threatsData = await threatsRes.json();

                    // Update Metrics
                    document.getElementById('metric-threats').innerText = healthData.threats_stored;
                    document.getElementById('metric-nodes').innerText = healthData.nodes.length;

                    // Update Table
                    const tbody = document.getElementById('table-body');
                    const emptyState = document.getElementById('empty-state');
                    
                    if (threatsData.threats.length > 0) {
                        emptyState.style.display = 'none';
                        tbody.innerHTML = '';
                        
                        // Reverse array to show newest at the top
                        const reversedThreats = [...threatsData.threats].reverse();
                        
                        reversedThreats.forEach(t => {
                            const row = `
                                <tr class="hover:bg-gray-750 transition-colors">
                                    <td class="p-4 text-gray-300">${t.received_at.split('.')[0].replace('T', ' ')}</td>
                                    <td class="p-4 text-blue-300 font-mono">${t.node_id}</td>
                                    <td class="p-4 text-red-300">${t.attack_type}</td>
                                    <td class="p-4"><span class="bg-red-900/50 text-red-200 px-2 py-1 rounded text-xs font-bold border border-red-700">${t.owasp}</span></td>
                                    <td class="p-4 text-gray-400 font-mono text-xs">${t.vector_hash.substring(0, 32)}...</td>
                                </tr>
                            `;
                            tbody.innerHTML += row;
                        });
                    } else {
                        emptyState.style.display = 'block';
                        tbody.innerHTML = '';
                    }
                } catch (error) {
                    console.error("Error fetching data:", error);
                }
            }

            // Fetch immediately, then every 2 seconds
            fetchData();
            setInterval(fetchData, 2000);
        </script>
    </body>
    </html>
    """
    return html_content


# ── 2. The API Endpoints (Backend) ───────────────────────────────

@app.get("/health")
def health():
    return {
        "status":         "hub_live",
        "threats_stored": len(threat_store),
        "nodes":          list(node_registry.keys())
    }

@app.post("/threats")
def receive_threat(threat: ThreatReport):
    # Register this node as active
    node_registry[threat.node_id] = datetime.utcnow().isoformat()

    if threat.vector_hash in known_hashes:
        return {
            "status": "duplicate_ignored",
            "total":  len(threat_store)
        }

    known_hashes.add(threat.vector_hash)
    record = threat.dict()
    record["received_at"] = datetime.utcnow().isoformat()
    threat_store.append(record)

    print(f"[HUB] ✓ Received threat from {threat.node_id} | Type: {threat.attack_type}")

    return {
        "status":        "stored",
        "total":         len(threat_store),
        "nodes_updated": list(node_registry.keys())
    }

@app.get("/threats")
def get_threats(limit: int = 100):
    return {
        "total":        len(threat_store),
        "threats":      threat_store[-limit:],
        "nodes_active": list(node_registry.keys())
    }

@app.get("/nodes")
def get_nodes():
    return {
        "nodes": node_registry,
        "count": len(node_registry)
    }

@app.delete("/threats/reset")
def reset_threats():
    """For demo resets only — clears the hub threat store."""
    threat_store.clear()
    known_hashes.clear()
    return {"status": "cleared"}


if __name__ == "__main__":
    print("=" * 60)
    print("  NOVA Federation Hub & Live Dashboard")
    print("  Dashboard UI: http://localhost:9000/")
    print("  API Base URL: http://localhost:9000/")
    print("=" * 60)
    uvicorn.run(app, host="127.0.0.1", port=9000)