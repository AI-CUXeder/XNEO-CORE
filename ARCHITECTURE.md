XNEO CORE — ARCHITECTURE (ย่อ)

เป้าหมายหลัก
- เร็ว: LLMLingua-2 + speculative decoding + KV-cache
- ประหยัด: 3-tier model router + semantic cache (FAISS) + 4-bit quantization
- แม่นยำ: self-consistency voting + ML-DSA-87 signing + self-healing fallback

ส่วนประกอบหลัก
1. Sieve
   - Normalize prompt, detect language (ไทย/อังกฤษ), apply heuristics.
   - Production: call LLMLingua-2 for multilingual normalization.

2. Router
   - Classify prompt length -> tier: small / medium / large.
   - Map each tier to model endpoint or local model with quantization.

3. Model Router
   - Adapter layer for model providers (local HF, REST, or provider APIs).
   - Implement speculative decoding + KV-cache integration.

4. Signer
   - All outputs are signed for provenance.
   - Demo uses ED25519 (PyNaCl). Production should use Dilithium5 (PQ) — blob 4595 bytes.

5. Cache
   - Semantic cache layer (FAISS) primary; fallback to in-memory LRU.
   - Target hit-rate >= 35% to reduce latency < 50ms for cache hits.

6. Healer
   - Retry strategies, local fallback model, or queued background reconciliation.
   - Always return signed output (even for healed/fallback responses).

7. Metadata / ML-DSA-87
   - Each response attaches deterministic metadata hash to support auditing and voting.

Deployment
- ENV NVIDIA_API_KEY: empty -> DEMO; present -> LIVE (connect to model provider).
- Container: Dockerfile provided for building demo image.
- CI: basic GitHub Actions to run smoke test.

Integration Points
- model_mapping.json (map tier->endpoint) (not included by default)
- secrets: use KMS or secret manager for production keys (do not commit)
- signer: replace signer.py with Dilithium5 implementation and secure key storage

Note: Blueprint secrets have been redacted.
