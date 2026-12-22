import math
import re
from dataclasses import dataclass, field

COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "letmein",
    "admin", "welcome", "monkey", "dragon", "password1",
}


@dataclass
class StrengthReport:
    score: int                    
    label: str
    entropy_bits: float
    suggestions: list[str] = field(default_factory=list)


def _pool_size(password: str) -> int:
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"\d", password):
        size += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        size += 32  # approximate size of common symbol sets
    return size


def check_strength(password: str) -> StrengthReport:
    """Estimate password strength using length, character variety, and common patterns."""
    suggestions = []

    if password.lower() in COMMON_PASSWORDS:
        return StrengthReport(0, "Very weak", 0.0, ["This is a commonly used password."])

    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters.")
    if not re.search(r"[a-z]", password):
        suggestions.append("Add lowercase letters.")
    if not re.search(r"\d", password):
        suggestions.append("Add numbers.")
    if not re.search(r"[^a-zA-Z0-9]", password):
        suggestions.append("Add symbols.")
    if re.search(r"(.)\1{2,}", password):
        suggestions.append("Avoid repeated characters like 'aaa'.")

    pool_size = _pool_size(password)
    entropy = math.log2(pool_size) * len(password) if pool_size > 0 else 0

    if entropy < 30:
        score = 0
        label = "Very weak"
    elif entropy < 50:
        score = 1
        label = "Weak"
    elif entropy < 70:
        score = 2
        label = "Moderate"
    elif entropy < 90:
        score = 3
        label = "Strong"
    else:
        score = 4
        label = "Very strong"

    return StrengthReport(score, label, entropy, suggestions)