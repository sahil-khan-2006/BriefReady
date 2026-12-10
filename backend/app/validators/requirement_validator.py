import re

VAGUE_TERMS = ["modern", "simple", "attractive", "professional", "fast", "as soon as possible", "asap", "user-friendly", "user friendly", "affordable", "high quality", "soon"]
IMPORTANT_MISSING = ["budget", "deadline", "timeline", "pages", "content", "deliverables", "hosting", "target audience"]

def validate(analysis: dict) -> dict:
    """Keep only evidence-backed confirmed/unclear claims; never trust an AI quote blindly."""
    original = analysis.get("original_request", "")
    confirmed, unclear = [], []
    for target, bucket in ((confirmed, analysis.get("confirmed", [])), (unclear, analysis.get("unclear", []))):
        for item in bucket:
            evidence = item.get("evidence")
            if isinstance(evidence, str) and evidence.strip() and evidence.strip().casefold() in original.casefold():
                target.append(item)
    missing = []
    for item in analysis.get("missing", []):
        # Missing findings never carry source evidence, even if the provider invents one.
        missing.append({"text": item.get("text", ""), "reason": item.get("reason")})
    terms = [term for term in VAGUE_TERMS if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", original, re.I)]
    return {**analysis, "confirmed": confirmed, "unclear": unclear, "missing": missing, "vague_terms": sorted(set(terms))}
