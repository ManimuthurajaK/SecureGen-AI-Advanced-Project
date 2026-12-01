from pydantic import BaseModel, Field
from typing import Any

class TextRequest(BaseModel):
    text: str = Field(min_length=1, max_length=12000)

class PromptScanRequest(TextRequest):
    block_on_threat: bool = True

class MaskRequest(TextRequest):
    mask_email: bool = True
    mask_phone: bool = True

class ValidationRequest(BaseModel):
    payload: Any

class HallucinationRequest(BaseModel):
    question: str
    reference_answer: str
    model_answer: str

class EvaluationRequest(BaseModel):
    question: str
    reference_answer: str
    model_answer: str
    model_name: str = "mock-model"

class GuardrailRequest(TextRequest):
    block_prompt_injection: bool = True
    block_pii: bool = False
