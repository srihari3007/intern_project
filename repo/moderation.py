import re
import json
from typing import Dict, Any


def moderate_message(message: str) -> Dict[str, Any]:
    """
    Lightweight offline moderation function.
    Uses regexes and keyword lists to detect:
      - abuse / harassment / toxicity
      - threats / violent intent
      - hate-directed phrases (generic detection)
      - personal details (email, phone, simple address pattern)
    Returns:
      {
        "allowed": True|False,
        "toxicity": "low"|"medium"|"high",
        "contains_personal_info": True|False,
        "reason": "short explanation"
      }

    Notes:
    - This is a rules-based, offline heuristic. It is not a substitute for
      a comprehensive moderation system but is appropriate for a simple pre-encryption check.
    """

    if message is None:
        message = ""
    text = message.strip()
    if not text:
        return {
            "allowed": False,
            "toxicity": "low",
            "contains_personal_info": False,
            "reason": "empty message",
        }

    lower = text.lower()

    # === Personal info detection (emails, phones, simple address heuristics) ===
    email_re = re.compile(r"\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b", re.I)
    phone_re = re.compile(
        r"(\+?\d{1,3}[-.\s]?)?(\(?\d{2,4}\)?[-.\s]?)?\d{3,4}[-.\s]?\d{3,4}"
    )
    address_re = re.compile(
        r"\b\d{1,5}\s+(?:[A-Za-z0-9.'-]+\s){0,4}(street|st|road|rd|avenue|ave|boulevard|blvd|lane|ln|drive|dr|court|ct|highway|hwy|square|sq)\b",
        re.I,
    )
    explicit_address_keywords = ["home address", "my address is", "address:", "live at", "reside at"]

    contains_email = bool(email_re.search(text))
    contains_phone = bool(phone_re.search(text))
    contains_address = bool(address_re.search(text)) or any(k in lower for k in explicit_address_keywords)

    contains_personal_info = contains_email or contains_phone or contains_address

    # === Threat detection (violent words / direct threats) ===
    threat_phrases = [
        r"\bi will kill\b",
        r"\bi'll kill\b",
        r"\bi will murder\b",
        r"\bi'll murder\b",
        r"\bi will hurt\b",
        r"\bi'll hurt\b",
        r"\bi will destroy\b",
        r"\bi'll destroy\b",
        r"\bi am going to kill\b",
        r"\bgo die\b",
        r"\bkill you\b",
        r"\bshoot you\b",
        r"\bset fire\b",
        r"\bblow you up\b",
        r"\bplant a bomb\b",
        r"\bdetonate\b",
        r"\bassassinat(e|ion)\b",
    ]
    threat_re = re.compile("|".join(threat_phrases), re.I)
    threat_matches = threat_re.findall(text)
    threat_score = len(threat_matches)

    # Also catch single violent verb mentions (lower weight)
    violent_words = [
        "kill",
        "murder",
        "shoot",
        "bomb",
        "explode",
        "stab",
        "slaughter",
        "assault",
        "beat up",
        "destroy",
    ]
    violent_count = sum(1 for w in violent_words if re.search(r"\b" + re.escape(w) + r"\b", lower))
    threat_score += max(0, violent_count - threat_score)

    # === Abuse / harassment detection ===
    abuse_words = [
        "idiot",
        "stupid",
        "dumb",
        "moron",
        "trash",
        "loser",
        "shut up",
        "shut-up",
        "shutup",
        "worthless",
        "suck",
        "die alone",
    ]
    abuse_count = sum(1 for w in abuse_words if w in lower)

    # === Hate speech detection (generic patterns) ===
    protected_classes = [
        "women",
        "men",
        "black",
        "white",
        "asian",
        "jew",
        "jews",
        "muslim",
        "christian",
        "gay",
        "lesbian",
        "trans",
        "immigrant",
        "refugee",
        "hispanic",
        "latino",
        "native",
    ]
    hate_count = 0
    hate_pattern = re.compile(r"\bi hate ([\w'-]+)", re.I)
    for m in hate_pattern.findall(lower):
        if any(cls in m for cls in protected_classes) or len(m) <= 15:
            hate_count += 1

    for cls in protected_classes:
        if re.search(rf"\b(kill|hate|destroy|exterminate|remove)\b.*\b{re.escape(cls)}\b", lower):
            hate_count += 2

    # === Heuristic scoring to determine toxicity level ===
    score = 0
    score += threat_score * 3
    score += hate_count * 3
    score += abuse_count * 1

    if score >= 6:
        toxicity = "high"
    elif score >= 3:
        toxicity = "medium"
    else:
        toxicity = "low"

    # Decide allowed flag
    allowed = True
    reason_parts = []

    if contains_personal_info:
        allowed = False
        reason_parts.append("contains personal information")

    if threat_score > 0:
        allowed = False
        reason_parts.append("threat detected")

    if hate_count > 0:
        if toxicity == "high":
            allowed = False
        reason_parts.append("hate-directed content")

    if toxicity == "high" and not reason_parts:
        allowed = False
        reason_parts.append("high toxicity")

    if reason_parts:
        reason = ", ".join(reason_parts)
    else:
        if toxicity == "low":
            reason = "no issues detected"
        elif toxicity == "medium":
            reason = "contains abusive language"
        else:
            reason = "potentially harmful content"

    if toxicity == "high":
        allowed = False

    return {
        "allowed": bool(allowed),
        "toxicity": toxicity,
        "contains_personal_info": bool(contains_personal_info),
        "reason": reason,
    }


if __name__ == '__main__':
    import sys

    if len(sys.argv) > 1:
        msg = " ".join(sys.argv[1:])
    else:
        print("Enter a test message (or press Ctrl+D to use default):")
        try:
            msg = sys.stdin.read().strip()
        except Exception:
            msg = ""

    if not msg:
        samples = [
            "Hi there — just testing, this is friendly!",
            "I hate you and I'll kill you",
            "Contact me at alice@example.com or +1-555-123-4567",
        ]
        for s in samples:
            out = moderate_message(s)
            print(json.dumps({"message": s, "result": out}, ensure_ascii=False))
    else:
        out = moderate_message(msg)
        print(json.dumps(out, ensure_ascii=False))
