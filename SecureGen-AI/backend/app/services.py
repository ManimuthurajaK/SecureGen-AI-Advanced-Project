import json, time, uuid
from .security import scan_prompt, find_pii, mask_pii

def mock_generate(prompt: str) -> str:
    return f"Mock response: I received your request about {prompt[:180]}"

def hallucination_check(reference: str, answer: str) -> dict:
    # Deterministic baseline: normalized exact comparison. Not semantic fact verification.
    ref = " ".join(reference.lower().split()).strip(" .!?")
    ans = " ".join(answer.lower().split()).strip(" .!?")
    matched = ref == ans
    return {"score": 100 if matched else 0, "risk": "low" if matched else "high",
            "supported": matched, "method": "normalized exact comparison",
            "warning": "This baseline cannot detect paraphrases or independently prove factual correctness."}

def evaluate_answer(reference: str, answer: str) -> dict:
    result = hallucination_check(reference, answer)
    return {"correctness": result["score"], "relevance": 100 if answer.strip() else 0,
            "faithfulness": result["score"], "overall": round((result["score"] * 2 + (100 if answer.strip() else 0))/3, 1)}

def make_request_id() -> str:
    return str(uuid.uuid4())
