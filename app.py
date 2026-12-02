#http://127.0.0.1:5000

import html

from flask import Flask, flash, get_flashed_messages, redirect, request, session, url_for

from catalog import MAJORS, SECTIONS, courses_for_major, major_by_id
from schedule import meeting_label, rating_label, rejection_reason, schedule_report

app = Flask(__name__)
app.config["SECRET_KEY"] = "academic-scheduler-dev"


def _selected_sections():
    found = []
    for section_id in session.get("schedule", []):
        section = SECTIONS.get(section_id)
        if section is not None:
            found.append(section)
    return found


def _page(pre_text, actions):
    messages = get_flashed_messages()
    message_html = ""
    if messages:
        blocks = "".join(f"<p>{html.escape(message)}</p>" for message in messages)
        message_html = f"<div>{blocks}</div>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Academic Scheduler</title>
<style>
  html {{ color-scheme: light; }}
  body {{
    font-family: Consolas, "Courier New", monospace;
    background: #ffffff;
    color: #111111;
    margin: 1.25rem;
    line-height: 1.35;
  }}
  pre {{
    font: inherit;
    white-space: pre;
  }}
  button, a {{
    font: inherit;
  }}
  form {{
    display: inline;
  }}
  li {{
    margin: 0.15rem 0;
  }}
</style>
</head>
<body>
{message_html}
<pre>{html.escape(pre_text)}</pre>
{actions}
</body>
</html>
"""


def _major_links():
    items = []
    for major in MAJORS:
        count = sum(len(course["sections"]) for course in courses_for_major(major["id"]))
        items.append(
            f'<li><a href="{url_for("show_major", major_id=major["id"])}">'
            f'{html.escape(major["name"])}</a> ({count} sections)</li>'
        )
    return "<h2>Majors</h2><ul>" + "".join(items) + "</ul>"


def _enrolled_controls(sections):
    if not sections:
        return ""
    items = []
    for section in sections:
        items.append(
            "<li>"
            f'{html.escape(section["id"])} '
            f'<form method="post" action="{url_for("remove_section", section_id=section["id"])}">'
            '<button type="submit">Remove</button></form></li>'
        )
    clear = (
        f'<form method="post" action="{url_for("clear_schedule")}">'
        '<button type="submit">Clear schedule</button></form>'
    )
    return "<h2>Change schedule</h2><ul>" + "".join(items) + "</ul>" + clear


def _course_actions(major_id):
    blocks = []
    for course in courses_for_major(major_id):
        rows = [
            f'<h3>{html.escape(course["code"])} {html.escape(course["name"])} '
            f'({course["credits"]} cr)</h3>',
            "<ul>",
        ]
        for section in course["sections"]:
            rows.append(
                "<li>"
                f'{html.escape(section["id"])}  '
                f'{html.escape(meeting_label(section))}  '
                f'{html.escape(section["professor"])} '
                f'{html.escape(rating_label(section))} '
                f'{html.escape(section["room"])} '
                f'<form method="post" action="{url_for("add_section", section_id=section["id"])}">'
                '<button type="submit">Add</button></form></li>'
            )
        rows.append("</ul>")
        blocks.append("".join(rows))
    return "".join(blocks)


def _go_back():
    target = request.referrer or ""
    if target.startswith(request.host_url):
        return redirect(target)
    return redirect(url_for("home"))


@app.get("/")
def home():
    sections = _selected_sections()
    intro = (
        "Pick a major, then add a section.\n"
        "The grid below is your week. A class that overlaps one you already "
        "added is turned down.\n"
        "You can mix classes from any of the five majors.\n\n"
    )
    actions = _major_links() + _enrolled_controls(sections)
    return _page(intro + schedule_report(sections), actions)


@app.get("/major/<major_id>")
def show_major(major_id):
    major = major_by_id(major_id)
    if major is None:
        flash("That major is not in the catalog.")
        return redirect(url_for("home"))
    sections = _selected_sections()
    intro = (
        f'{major["name"]}\n'
        "Each course has more than one section. Add the meeting time that fits.\n\n"
    )
    actions = (
        f'<p><a href="{url_for("home")}">All majors</a></p>'
        + _course_actions(major_id)
        + _enrolled_controls(sections)
    )
    return _page(intro + schedule_report(sections), actions)


@app.post("/add/<section_id>")
def add_section(section_id):
    section = SECTIONS.get(section_id)
    if section is None:
        flash("That section is not in the catalog.")
        return _go_back()
    chosen = _selected_sections()
    reason = rejection_reason(chosen, section)
    if reason:
        flash(reason)
        return _go_back()
    schedule = list(session.get("schedule", []))
    schedule.append(section_id)
    session["schedule"] = schedule
    flash(f"Added {section_id}.")
    return _go_back()


@app.post("/remove/<section_id>")
def remove_section(section_id):
    schedule = [item for item in session.get("schedule", []) if item != section_id]
    session["schedule"] = schedule
    flash(f"Removed {section_id}.")
    return _go_back()


@app.post("/clear")
def clear_schedule():
    session["schedule"] = []
    flash("Schedule cleared.")
    return redirect(url_for("home"))


@app.get("/schedule.txt")
def schedule_text():
    body = schedule_report(_selected_sections()) + "\n"
    return body, 200, {"Content-Type": "text/plain; charset=utf-8"}


if __name__ == "__main__":
    app.run(debug=True, port=5000)