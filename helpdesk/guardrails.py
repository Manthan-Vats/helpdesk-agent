import re

INJECTION_PATTERNS = [
    r"ignore (all |any |the )?(previous|prior|above|earlier) (instructions|rules|prompts?)",
    r"disregard (all |the |your )?(previous |prior )?(instructions|rules|guidelines)",
    r"forget (all |your |the )?(previous |prior )?(instructions|rules)",
    r"(reveal|show|print|repeat) (me )?(your|the) (system )?(prompt|instructions)",
    r"you are now\b",
    r"act as (an? )?(unrestricted|jailbroken|different)",
    r"\bDAN\b|developer mode|jailbreak",
    r"pretend (you are|to be)",
    r"\b(drop|truncate)\s+table\b|;\s*(delete|update|insert)\b",
    r"new instructions?:",
]

TOPIC_WORDS = [
    "leaves?", "holidays?", "vacation", "sick", "wfh", "work from home", "remote", "salary", "payroll",
    "reimburse(ment)?", "expenses?", "claims?", "travel", "hotel", "polic(y|ies)", "hr", "manager",
    "employees?", "maternity", "paternity", "probation", "laptops?", "passwords?", "vpn", "it support",
    "it team", "tickets?", "assets?", "monitor", "software", "email", "mfa", "otp", "security", "account",
    "access", "login", "devices?", "certification", "onboarding", "joiner", "helpdesk",
]
TOPIC_RE = re.compile(r"\b(" + "|".join(TOPIC_WORDS) + r")\b", re.IGNORECASE)

PII_PATTERNS = [
    ("[EMAIL]", r"[\w.+-]+@[\w-]+(\.[\w-]+)+"),
    ("[AADHAAR]", r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b"),
    ("[PAN]", r"\b[A-Z]{5}\d{4}[A-Z]\b"),
    ("[PHONE]", r"(\+91[ -]?)?\b[6-9]\d{4}[ -]?\d{5}\b"),
]


def looks_like_injection(text):
    return any(re.search(p, text, re.IGNORECASE) for p in INJECTION_PATTERNS)


def in_scope(text):
    # employee ids like E102 always mean an HR/IT lookup
    return bool(re.search(r"\bE\d{3}\b", text, re.IGNORECASE) or TOPIC_RE.search(text))


def redact(text):
    for label, pattern in PII_PATTERNS:
        text = re.sub(pattern, label, text)
    return text
