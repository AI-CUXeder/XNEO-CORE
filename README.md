XNEO-CORE
=========
Top-1 pipeline demo-ready for rapid prototyping and Copilot-driven extensions.

Highlights
- Sieve (prompt normalization + language fallback)
- Router (short/medium/long model tiers)
- Signer (demo ED25519; production: replace with Dilithium5)
- Healer (fallback strategies)
- Cache (in-memory semantic cache demo)

Quickstart (demo)
1. Create and activate venv:
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
2. Install deps:
   pip install -r requirements.txt
3. Run service:
   export NVIDIA_API_KEY=""   # optional; non-empty toggles LIVE mode
   uvicorn xneo.orchestrator:app --reload --host 0.0.0.0 --port 8000
4. Test:
   curl -X POST "http://localhost:8000/infer" -H "Content-Type: application/json" -d '{"prompt":"สวัสดีครับ ช่วยอธิบายสั้นๆ","top_k":1}'

See ARCHITECTURE.md for design details. LICENSE: MIT (included).
