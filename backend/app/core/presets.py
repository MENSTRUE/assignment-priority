from __future__ import annotations

PRIORITY_GUIDANCE: dict[str, dict[str, str]] = {
    "high": {
        "label": "HIGH PRIORITY",
        "action": "Schedule in your immediate deep-work block before lower-urgency tasks.",
    },
    "medium": {
        "label": "MEDIUM PRIORITY",
        "action": "Plan for today's regular study queue after high-priority deliverables.",
    },
    "low": {
        "label": "LOW PRIORITY",
        "action": "Defer to light-energy hours or batch with routine maintenance tasks.",
    },
}

RAW_PRESETS: list[dict[str, str]] = [
    {
        "id": "exam_urgent",
        "label": "Submit final exam project",
        "task": "Submit final machine learning project report and prepare exam presentation",
        "preferred_category": "Work",
        "deadline_note": "Tonight 23:59",
    },
    {
        "id": "pay_bills",
        "label": "Pay tuition / urgent bill",
        "task": "Pay overdue semester bill and confirm bank transfer receipt immediately",
        "preferred_category": "Finance",
        "deadline_note": "Today",
    },
    {
        "id": "study_notes",
        "label": "Review weekly lecture notes",
        "task": "Review lecture notes and complete practice exercises for next week",
        "preferred_category": "Education",
        "deadline_note": "This week",
    },
    {
        "id": "doctor_health",
        "label": "Schedule medical checkup",
        "task": "Book urgent doctor appointment and pick up prescription medicine",
        "preferred_category": "Health",
        "deadline_note": "Tomorrow",
    },
    {
        "id": "clean_desk",
        "label": "Organize desk & files",
        "task": "Clean study desk and organize optional reading bookmarks when free",
        "preferred_category": "Personal",
        "deadline_note": "Weekend",
    },
]


def resolve_presets(available_categories: list[str]) -> list[dict[str, str]]:
    cat_lower = {c.lower(): c for c in available_categories}
    fallback = available_categories[0] if available_categories else "General"
    resolved: list[dict[str, str]] = []
    for p in RAW_PRESETS:
        pref = p["preferred_category"].lower()
        matched = cat_lower.get(pref)
        if matched is None:
            for k, orig in cat_lower.items():
                if pref in k or k in pref:
                    matched = orig
                    break
        resolved.append(
            {
                "id": p["id"],
                "label": p["label"],
                "task": p["task"],
                "category": matched or fallback,
                "deadline_note": p["deadline_note"],
            }
        )
    return resolved
