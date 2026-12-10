def generate_brief(analysis: dict) -> dict:
    confirmed = analysis.get("confirmed", [])
    unresolved = [x["text"] for x in analysis.get("unclear", [])] + [x["text"] for x in analysis.get("missing", [])]
    phrases = " ".join(x.get("text", "") for x in confirmed)
    title = next((x.strip().capitalize() for x in phrases.split(".") if x.strip()), "New project")[:90]
    return {"title": title, "overview": "Project scope assembled from the client’s explicitly stated requirements. Confirm open decisions with the client before committing to scope.", "objectives": [x["text"] for x in confirmed[:4]], "confirmed_requirements": confirmed, "unresolved_requirements": list(dict.fromkeys(unresolved)), "features": [], "deliverables": [], "timeline": "To be confirmed", "budget": "To be confirmed", "client_responsibilities": "To be confirmed", "notes": "This brief is a working draft. Optional suggestions have not been presented as agreed scope."}
