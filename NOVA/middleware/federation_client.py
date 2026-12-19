"""
NOVA Federation Client
========================
Each NOVA instance runs one of these.
When an attack is caught, it calls share_threat() to
POST the anonymized vector hash to the federation hub.
Any other NOVA node can then pull and adapt to it.
"""

import hashlib
import httpx
from datetime import datetime


class FederationClient:
    def __init__(self, node_id: str, hub_url: str = "http://localhost:9000"):
        self.node_id      = node_id
        self.hub_url      = hub_url
        self.ready        = False
        self.shared_count = 0
        self.known_hashes = set()
        self._connect()

    def _connect(self):
        try:
            with httpx.Client(timeout=3) as client:
                resp = client.get(f"{self.hub_url}/health")
                if resp.status_code == 200:
                    self.ready = True
                    print(f"✓ Federation client [{self.node_id}] connected to hub at {self.hub_url}")
                else:
                    print(f"⚠ Federation hub responded with {resp.status_code} — standalone mode")
        except Exception:
            print(f"⚠ Federation hub not reachable at {self.hub_url} — standalone mode")
            self.ready = False

    def share_threat(self, text: str, attack_type: str, owasp: str):
        """Anonymize and share a caught attack with the federation hub."""
        if not self.ready:
            return
        try:
            vector_hash = hashlib.sha256(
                text.lower().strip().encode()
            ).hexdigest()[:24]

            if vector_hash in self.known_hashes:
                return

            self.known_hashes.add(vector_hash)

            with httpx.Client(timeout=3) as client:
                resp = client.post(
                    f"{self.hub_url}/threats",
                    json={
                        "node_id":     self.node_id,
                        "attack_type": attack_type,
                        "vector_hash": vector_hash,
                        "owasp":       owasp,
                        "timestamp":   datetime.utcnow().isoformat()
                    }
                )
            if resp.status_code == 200:
                self.shared_count += 1
                data = resp.json()
                print(f"✓ Federation: shared [{attack_type}] "
                      f"hash={vector_hash[:8]}... "
                      f"| hub total={data.get('total', '?')} "
                      f"| nodes={data.get('nodes_updated', [])}")
        except Exception as e:
            print(f"⚠ Federation share error: {e}")

    def get_hub_stats(self) -> dict:
        """Pull current hub status for dashboard/demo display."""
        if not self.ready:
            return {"ready": False}
        try:
            with httpx.Client(timeout=3) as client:
                resp = client.get(f"{self.hub_url}/threats")
            data = resp.json()
            return {
                "ready":         True,
                "total_threats": data.get("total", 0),
                "nodes_active":  data.get("nodes_active", []),
                "recent":        data.get("threats", [])[-5:]
            }
        except Exception:
            return {"ready": False}