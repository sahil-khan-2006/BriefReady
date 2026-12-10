def generate_questions(analysis: dict) -> list[dict]:
    questions=[]
    mapping={"Project budget":"What budget range have you set aside for this project?", "Project deadline":"When do you need the completed project, and are there any key milestones?", "Project timeline":"What timeline or key milestones should we plan around?", "Project pages":"How many pages or distinct screens should the project include?", "Project content":"Who will provide the copy, images and other content?", "Project deliverables":"What specific files or deliverables would you like at handoff?", "Project hosting":"Who will arrange hosting and domain access?", "Project target audience":"Who is the primary audience for this project?"}
    for i,item in enumerate(analysis.get("unclear", [])):
        questions.append({"text":f"Could you clarify what you mean by {item['text']!r}? What would a successful outcome look like?","priority":"High" if i<2 else "Medium"})
    for item in analysis.get("missing", []):
        text=item.get("text","")
        question=next((v for k,v in mapping.items() if k.casefold()==text.casefold()),f"Could you share your expectations for {text.removeprefix('Project ')}?")
        questions.append({"text":question,"priority":"High" if any(x in text.casefold() for x in ("deadline","budget","deliverable")) else "Medium"})
    # Preserve order, avoid duplicate prompts; UI can edit the resulting list.
    result=[]; seen=set()
    for q in questions:
        if q["text"].casefold() not in seen: seen.add(q["text"].casefold()); result.append(q)
    return result
