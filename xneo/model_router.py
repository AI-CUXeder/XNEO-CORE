import os, time, logging
logger = logging.getLogger(__name__)

TIER_MODEL = {
    "small": os.getenv("XNEO_MODEL_SMALL", "gpt2"),
    "medium": os.getenv("XNEO_MODEL_MEDIUM", "gpt2"),
    "large": os.getenv("XNEO_MODEL_LARGE", "gpt2"),
}

try:
    from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
    _TRANSFORMERS_AVAILABLE = True
except Exception:
    _TRANSFORMERS_AVAILABLE = False

try:
    import bitsandbytes as bnb
    _BNB_AVAILABLE = True
except Exception:
    _BNB_AVAILABLE = False

_loaded = {}

def _load_hf_model(model_id: str):
    if model_id in _loaded:
        return _loaded[model_id]
    if _TRANSFORMERS_AVAILABLE and _BNB_AVAILABLE:
        try:
            tok = AutoTokenizer.from_pretrained(model_id, use_fast=True)
            model = AutoModelForCausalLM.from_pretrained(
                model_id,
                load_in_4bit=True,
                device_map="auto",
                trust_remote_code=True
            )
            gen = pipeline("text-generation", model=model, tokenizer=tok, device=0)
            _loaded[model_id] = gen
            logger.info("Loaded HF model (4-bit) %s", model_id)
            return gen
        except Exception as e:
            logger.warning("Failed to load 4-bit model %s: %s", model_id, e)
    if _TRANSFORMERS_AVAILABLE:
        try:
            tok = AutoTokenizer.from_pretrained(model_id, use_fast=True)
            model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")
            gen = pipeline("text-generation", model=model, tokenizer=tok, device=0)
            _loaded[model_id] = gen
            logger.info("Loaded HF model %s", model_id)
            return gen
        except Exception as e:
            logger.warning("Failed to load HF model %s: %s", model_id, e)
    return None

def generate_response(prompt: str, tier: str, top_k: int = 1) -> str:
    delays = {"small": 0.03, "medium": 0.12, "large": 0.35}
    time.sleep(delays.get(tier, 0.1))
    model_id = TIER_MODEL.get(tier, "gpt2")
    if _TRANSFORMERS_AVAILABLE:
        gen = _load_hf_model(model_id)
        if gen:
            try:
                out = gen(prompt, max_new_tokens=256, do_sample=True, top_k=50, num_return_sequences=1)
                text = out[0]["generated_text"]
                return f"[{tier.upper()}-HF] " + text
            except Exception as e:
                logger.warning("HF generation failed: %s", e)
    return f"[{tier.upper()}-DEMO] {prompt}"
