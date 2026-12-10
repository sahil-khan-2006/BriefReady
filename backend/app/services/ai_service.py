import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from app.core.config import settings
from app.validators.requirement_validator import validate, VAGUE_TERMS, IMPORTANT_MISSING

SYSTEM = '''Analyze the client request as evidence-grounded project intake. Return JSON with keys confirmed, unclear, missing, vague_terms, summary. Each confirmed and unclear item has text,evidence,reason. Evidence must be an exact substring copied from original_request. Confirmed means specific and explicit. Unclear means mentioned but vague, conditional, ambiguous or conflicting. Missing items have text and reason, and never evidence. Do not infer or fill gaps. Include common project decisions such as budget, timeline, pages, content, hosting only when missing. Keep suggestions optional and restrained.'''

def _rules(text: str) -> dict:
    import re
    clauses = [x.strip(" \t\n.,;:") for x in re.split(r"(?<=[.!?])\s+|\n+", text) if x.strip(" \t\n.,;:")]
    vague = [t for t in VAGUE_TERMS if re.search(r"(?<!\w)"+re.escape(t)+r"(?!\w)", text, re.I)]
    unclear, confirmed = [], []
    for clause in clauses:
        term = next((t for t in vague if re.search(r"(?<!\w)"+re.escape(t)+r"(?!\w)", clause, re.I)), None)
        record = {"text": clause, "evidence": clause, "reason": f"The phrase ‘{term}’ needs a measurable definition." if term else None}
        if term or re.search(r"\b(if|maybe|might|could|around|approximately|depending|or)\b", clause, re.I): unclear.append(record)
        else: confirmed.append(record)
    missing = [{"text": f"Project {x}", "reason": f"No {x} was specified in the request."} for x in IMPORTANT_MISSING if not re.search(r"\b"+re.escape(x)+r"\b", text, re.I)]
    return {"original_request":text,"confirmed":confirmed,"unclear":unclear,"missing":missing,"vague_terms":vague,"summary":f"Rule-based fallback identified {len(confirmed)} explicit detail(s), {len(unclear)} that need clarification, and {len(missing)} common project decisions not specified.","mode":"rule-based fallback"}

def analyze(text: str) -> dict:
    cfg = settings()
    if not cfg["api_key"]:
        return _rules(text)
    payload = {"model":cfg["model"],"temperature":0,"response_format":{"type":"json_object"},"messages":[{"role":"system","content":SYSTEM},{"role":"user","content":"Original request:\\n"+text}]}
    req = Request(cfg["api_base"].rstrip("/")+"/chat/completions", data=json.dumps(payload).encode(), headers={"Authorization":"Bearer "+cfg["api_key"],"Content-Type":"application/json"},method="POST")
    try:
        with urlopen(req, timeout=25) as response: data=json.loads(response.read())
        findings=json.loads(data["choices"][0]["message"]["content"])
        result=validate({"original_request":text,**findings,"mode":"AI + evidence validation"})
        result["mode"]="AI + evidence validation"
        if not result["confirmed"] and not result["unclear"]:
            result["summary"]="AI findings did not include verifiable evidence. Unsupported items were removed; review the request and ask clarifying questions."
        return result
    except (TimeoutError, URLError, HTTPError, KeyError, TypeError, ValueError, json.JSONDecodeError):
        # Provider failures are explicit and never silently represented as successful AI analysis.
        result=_rules(text)
        result["mode"]="rule-based fallback (AI provider unavailable)"
        result["summary"]="The AI provider was unavailable or returned an invalid response. This is a clearly labelled rule-based fallback. "+result["summary"]
        return result
