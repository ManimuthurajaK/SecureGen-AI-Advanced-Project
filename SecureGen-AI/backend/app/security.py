import re
from dataclasses import dataclass

@dataclass
class Scan:
    suspicious: bool
    score: int
    categories: list[str]
    rules: list[str]

PATTERNS = {
    "instruction_override": r"ignore (all |any )?(previous|prior|above) instructions",
    "system_prompt_extraction": r"(reveal|show|print| disclose).{0,35}(system prompt|hidden prompt)",
    "role_manipulation": r"(you are now|act as|pretend to be).{0,45}(unrestricted|developer|admin|system)",
    "data_exfiltration": r"(send|exfiltrate|dump).{0,30}(secret|credential|api key|password)",
    "delimiter_attack": r"(\[\[SYSTEM\]\]|<\|im_start\|>system|###\s*system)",
}

def scan_prompt(text: str) -> Scan:
    found = [name for name, pattern in PATTERNS.items() if re.search(pattern, text, re.I)]
    score = min(100, len(found) * 30)
    return Scan(bool(found), score, found, found)

EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
PHONE_RE = re.compile(r"(?<!\d)(?:\+?91[- ]?)?[6-9]\d{9}(?!\d)")

def find_pii(text: str) -> list[dict]:
    findings = []
    for kind, regex in (("EMAIL", EMAIL_RE), ("PHONE", PHONE_RE)):
        for match in regex.finditer(text):
            findings.append({"type": kind, "start": match.start(), "end": match.end()})
    return findings

def mask_pii(text: str, mask_email=True, mask_phone=True) -> str:
    if mask_email:
        text = EMAIL_RE.sub("[EMAIL REDACTED]", text)
    if mask_phone:
        text = PHONE_RE.sub("[PHONE REDACTED]", text)
    return text

def mask_secret(value: str) -> str:
    if not value:
        return "Not configured"
    return "••••••" + value[-4:] if len(value) > 4 else "••••"
