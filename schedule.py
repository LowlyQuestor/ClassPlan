
DAY_ORDER = "MTWRF"
DAY_LABELS = {
    "M": "Monday",
    "T": "Tuesday",
    "W": "Wednesday",
    "R": "Thursday",
    "F": "Friday",
}
DAY_SHORT = {
    "M": "Mon",
    "T": "Tue",
    "W": "Wed",
    "R": "Thu",
    "F": "Fri",
}

DAY_START = 8 * 60
DAY_END = 22 * 60
SLOT = 30
TIME_W = 8
COL_W = 24


def clock(minutes):
    hour, minute = divmod(minutes, 60)
    suffix = "AM" if hour < 12 else "PM"
    hour12 = hour % 12 or 12
    return f"{hour12}:{minute:02d} {suffix}"


def days_label(days):
    patterns = {
        "MWF": "Mon/Wed/Fri",
        "TR": "Tue/Thu",
        "MW": "Mon/Wed",
    }
    if days in patterns:
        return patterns[days]
    return "/".join(DAY_SHORT[day] for day in days)


def meeting_label(section):
    if section["start_min"] is None:
        return "Async/TBA"
    return (
        f"{days_label(section['days'])}  "
        f"{clock(section['start_min'])}-{clock(section['end_min'])}"
    )


def rating_label(section):
    if section["rating"] is None:
        return "Rating N/A"
    return f"Rating {section['rating']}/100"


def _clip(text, width):
    text = " ".join(text.split())
    if len(text) <= width:
        return text.ljust(width)
    if width <= 3:
        return text[:width]
    return text[: width - 3] + "..."


def _shared_days(left, right):
    return [day for day in DAY_ORDER if day in left["days"] and day in right["days"]]


def rejection_reason(chosen, new_section):
    for current in chosen:
        if current["id"] == new_section["id"]:
            return f"{new_section['id']} is already on your schedule."
        if current["course_code"] == new_section["course_code"]:
            return (
                f"{new_section['course_code']} is already on your schedule as "
                f"{current['id']}. Remove it before adding another section."
            )
        if current["start_min"] is None or new_section["start_min"] is None:
            continue  # async/TBA sections can't overlap anything
        shared = _shared_days(current, new_section)
        starts = max(current["start_min"], new_section["start_min"])
        ends = min(current["end_min"], new_section["end_min"])
        if shared and starts < ends:
            day_text = ", ".join(DAY_LABELS[day] for day in shared)
            return (
                f"{new_section['id']} overlaps {current['id']} on {day_text} "
                f"({clock(starts)}-{clock(ends)})."
            )
    return None


def _covering(sections, day, slot):
    return [
        section
        for section in sections
        if day in section["days"] and section["start_min"] <= slot < section["end_min"]
    ]


def _cell(sections, day, slot):
    occupying = _covering(sections, day, slot)
    if not occupying:
        return _clip("", COL_W)
    if len(occupying) > 1:
        ids = "/".join(section["id"] for section in occupying)
        return _clip(f"CONFLICT {ids}", COL_W)

    section = occupying[0]
    row = (slot - section["start_min"]) // SLOT
    if row == 0:
        text = f"{section['id']} {section['course_name']}"
    elif row == 1:
        last_name = section["professor"].replace("Dr. ", "")
        text = f"  {last_name} / {section['room']}"
    else:
        text = "  ..."
    return _clip(text, COL_W)


def calendar_text(sections):
    header = " " * TIME_W + " | " + " | ".join(
        _clip(DAY_LABELS[day], COL_W) for day in DAY_ORDER
    )
    rule = "-" * TIME_W + "-+-" + "-+-".join("-" * COL_W for _ in DAY_ORDER)
    rows = [header, rule]
    slot = DAY_START
    while slot <= DAY_END:
        label = f"{clock(slot):>{TIME_W}}"
        if slot == DAY_END:
            cells = [_clip("", COL_W) for _ in DAY_ORDER]
        else:
            cells = [_cell(sections, day, slot) for day in DAY_ORDER]
        rows.append(label + " | " + " | ".join(cells))
        slot += SLOT
    return "\n".join(rows)


def schedule_report(sections):
    credits = sum(section["credits"] for section in sections)
    lines = [
        "ACADEMIC SCHEDULE",
        "Weekdays, 8:00 AM to 10:00 PM",
        f"Classes: {len(sections)}    Credits: {credits}",
        "",
        calendar_text(sections),
        "",
        "ENROLLED",
    ]
    if not sections:
        lines.append("  (none yet)")
    ordered = sorted(sections, key=lambda section: (section["start_min"] is None, section["start_min"] or 0, section["id"]))
    for section in ordered:
        lines.append(
            f"  {section['id']}  {section['course_code']} {section['course_name']} "
            f"({section['credits']} cr)"
        )
        lines.append(
            f" {meeting_label(section)} | "
            f"{section['professor']} | "
            f"{rating_label(section)} | "
            f"{section['room']}"
        )
    return "\n".join(lines)