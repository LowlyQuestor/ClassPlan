"""
Times: 8:00am - 10:00 (20:00) pm
MTWRF
Sections with no meeting time display blank / async / tba
Ratings are listed 0-100, no rating means no one has rated the class yet
"""

MAJORS = [
    {"id": "forensic-science", "name": "Forensic Science"},
    {"id": "computer-science", "name": "Computer Science"},
    {"id": "data-science", "name": "Data Science"},
    {"id": "criminal-justice", "name": "Criminal Justice"},
    {"id": "psychology", "name": "Psychology"},
]


def _minutes(clock):
    if clock is None:
        return None
    hour, minute = clock.split(":")
    return int(hour) * 60 + int(minute)


def _course(major, code, name, credits, sections):
    built = []
    for section_id, professor, days, start, end, room, rating in sections:
        built.append(
            {
                "id": section_id,
                "professor": professor,
                "days": days,
                "start": start,
                "end": end,
                "start_min": _minutes(start),
                "end_min": _minutes(end),
                "room": room,
                "course_code": code,
                "course_name": name,
                "major": major,
                "credits": credits,
                "rating": rating,
            }
        )
    return {
        "major": major,
        "code": code,
        "name": name,
        "credits": credits,
        "sections": built,
    }


def _section(section_id, professor, days, start, end, room, rating):
    return (section_id, professor, days, start, end, room, rating)


COURSES = [
    _course("forensic-science", "FORS1100", "Forensic LLC", 0, [
        _section("FORS1100-01", "Marisia A. Fikiet", "M", "17:00", "18:00", "WSHL 111", 54),
        _section("FORS1100-02", "Samantha Jean Sawyer", "M", "17:00", "18:00", "WSHL 112", 47),
    ]),
    _course("forensic-science", "FORS2215", "Intro to Forensic Science", 3, [
        _section("FORS2215-01", "Belen Lemieux", "T", "17:30", "20:15", "KAPL 107", None),
        _section("FORS2215-02", "Christine C Hsiao", "F", "09:30", "12:15", "BCKM 120", None),
    ]),
    _course("forensic-science", "FORS2217", "Intro to Forensic Science 2", 3, [
        _section("FORS2217-01", "Peter Valentin", "M", "12:30", "15:15", "STHC 110", 57),
        _section("FORS2217-02", "Heather Coyle", "T", "12:30", "15:15", "WSHL 112", 65),
        _section("FORS2217-03", "Heather Coyle", "W", "14:00", "16:45", "BCKM 120", 65),
        _section("FORS2217-04", "Shikha Sharma", "R", "12:30", "15:15", "WSHL 112", 32),
        _section("FORS2217-05", "Heather Coyle", "F", "09:30", "12:15", "ECHL 206", 65),
    ]),
    _course("forensic-science", "FORS3325", "Forensic Pathology", 3, [
        _section("FORS3325-01", "Amanda L Masters", "R", "14:00", "16:45", "DODD 101L", None),
    ]),
    _course("forensic-science", "FORS4415", "Forensic Scene Investigation", 3, [
        _section("FORS4415-01", "Jennilee Dicocco", "W", "17:30", "20:15", "DODD 204", None),
        _section("FORS4415-02", "Bridget Brosahan", "W", "09:30", "12:15", "DODD 204", None),
        _section("FORS4415-03", "Gerald D Narowski", "T", "09:30", "12:15", "DODD 204", 81),
        _section("FORS4415-04", "Bridget Brosahan", "R", "09:30", "12:15", "DODD 204", None),
        _section("FORS4415-05", "Kenneth David DeMarco", "T", "17:30", "20:15", "DODD 204", None),
        _section("FORS4415-06", "Bridget Brosahan", "T", "14:00", "16:45", "DODD 204", None),
        _section("FORS4415-07", "Gerald D Narowski", "R", "14:00", "16:45", "DODD 204", 81),
    ]),
    _course("computer-science", "CSCI1109", "Intro to Computing", 3, [
        _section("CSCI1109-01", "Eric Brisart", "MW", "12:30", "13:45", "BCKM 210", 53),
    ]),
    _course("computer-science", "CSCI1110", "Intro to C Programming", 3, [
        _section("CSCI1110-01", "Muhammad Aminul Islam", "TRF", "11:00", "11:50", "BCKM 232", None),
        _section("CSCI1110-02", "Muhammad Aminul Islam", "MWF", "14:00", "15:15", "KAPL 206", None),
    ]),
    _course("computer-science", "CSCI2210", "Java Programming", 3, [
        _section("CSCI2210-01", "Thomas Richard Rossi", "W", "17:00", "19:45", "KAPL 107", 44),
    ]),
    _course("computer-science", "CSCI2226", "Data Structures and Algorithms", 3, [
        _section("CSCI2226-01", "Frederick C Rodriguez", "TR", "12:30", "13:45", "BCKM 226", 73),
    ]),
    _course("computer-science", "CSCI3320", "Operating Systems", 3, [
        _section("CSCI3320-01", "Tochukwu A. Ikwunne", "MW", "11:30", "12:15", "KAPL 101", None),
        _section("CSCI3320-02", "Tochukwu A. Ikwunne", "MW", "09:30", "10:45", "KAPL 101", None),
    ]),
    _course("data-science", "DSCI6001", "Math for Data Science", 3, [
        _section("DSCI6001-01", "Mohsen Sarraf", "", None, None, "TBA", 50),
        _section("DSCI6001-02", "Mohsen Sarraf", "", None, None, "TBA", 50),
    ]),
    _course("data-science", "DSCI6002", "Intro to Data Science", 3, [
        _section("DSCI6002-01", "Divtesh Pithadia", "", None, None, "TBA", None),
    ]),
    _course("data-science", "DSCI6011", "Deep Learning", 3, [
        _section("DSCI6011-01", "Mohamad El Baker Nassar", "TR", "09:30", "10:45", "KAPL 102", None),
    ]),
    _course("data-science", "DSCI6015", "AI and Cybersecurity", 3, [
        _section("DSCI6015-01", "Vahid Behzadan", "TR", "15:30", "16:45", "KAPL 102", 41),
    ]),
    _course("data-science", "DSCI6612", "Intro Artificial Intelligence", 3, [
        _section("DSCI6612-01", "Saida Elmi", "MW", "15:30", "16:45", "KAPL 107", None),
    ]),
    _course("criminal-justice", "CJST1100", "Intro to Criminal Justice", 3, [
        _section("CJST1100-01", "Nicolas Travisano", "TR", "09:30", "10:45", "MAXY 126", None),
        _section("CJST1100-02", "Agnetha Anna Gillbanks", "MW", "12:30", "13:45", "KAPL 101", None),
        _section("CJST1100-03", "Sudeshna Das", "", None, None, "TBA", None),
        _section("CJST1100-04", "Agnetha Anna Gillbanks", "MW", "14:00", "15:15", "KAPL 210", None),
        _section("CJST1100-05", "Anothy M Bouchard", "", None, None, "TBA", 62),
    ]),
    _course("criminal-justice", "CJST1102", "Criminal Law", 3, [
        _section("CJST1102-01", "Elia Gregory Cerriteli", "TR", "08:30", "09:15", "DODD 104", None),
        _section("CJST1102-02", "Rosanna L Cappetta", "T", "18:30", "21:15", "DODD 102A", 64),
        _section("CJST1102-03", "Daniel K Maxwell", "MW", "14:00", "15:15", "MAXY 124", 89),
        _section("CJST1102-04", "Sean Patrick McGuinness", "W", "18:30", "21:15", "DODD 102A", None),
        _section("CJST1102-05", "Daniel K Maxwell", "MW", "11:00", "12:15", "MAXY 124", 89),
    ]),
    _course("criminal-justice", "CJST2280", "Serial Criminals", 3, [
        _section("CJST2280-01", "Mirlinda Ndrecka", "TR", "09:30", "10:45", "MAXY 124", 70),
        _section("CJST2280-02", "Mirlinda Ndrecka", "TR", "11:00", "12:15", "ECHL 209", 70),
    ]),
    _course("criminal-justice", "CJST3311", "Criminology", 3, [
        _section("CJST3311-01", "Elliot P Gamelin", "TR", "14:00", "15:15", "WSHL 111", None),
        _section("CJST3311-02", "Elliot P Gamelin", "TR", "15:30", "16:45", "KAPL 203", None),
        _section("CJST3311-03", "Jane Miller", "MW", "11:00", "12:15", "HARI 116", None),
        _section("CJST3311-04", "Maurice St Matthews", "TR", "09:30", "10:45", "MAXY 212", None),
        _section("CJST3311-05", "Jasmine Kaur", "", None, None, "TBA", None),
    ]),
    _course("criminal-justice", "CJST4411", "Victimology", 3, [
        _section("CJST4411-01", "Bernadette T Muscat", "", None, None, "TBA", 64),
    ]),
    _course("psychology", "PSYC1111", "Intro to Psychology", 3, [
        _section("PSYC1111-01", "Joseph Frederick", "", None, None, "TBA", 52),
        _section("PSYC1111-02", "Johanna Hellgren", "MW", "15:30", "16:45", "HARI 231", None),
        _section("PSYC1111-03", "Lauren Stornelli", "TR", "12:30", "13:45", "WSHL 111", None),
        _section("PSYC1111-04", "Beverly Salzman", "TR", "09:30", "10:45", "MAXY 203", 27),
        _section("PSYC1111-05", "Keegan David Carr", "TR", "08:00", "09:15", "KAPL 210", None),
    ]),
    _course("psychology", "PSYC2205", "Forensic Psychology", 3, [
        _section("PSYC2205-01", "Johanna Hellgren", "MW", "12:30", "13:45", "HARI 231", None),
        _section("PSYC2205-02", "Lauren Stornelli", "TR", "11:00", "12:15", "ECHL 8", None),
        _section("PSYC2205-03", "Fadia Narchet", "TR", "12:30", "13:45", "ECHL 8", 52),
        _section("PSYC2205-04", "Johanna Hellgren", "MW", "14:00", "15:15", "HARI 231", None),
        _section("PSYC2205-05", "Fadia Narchet", "TR", "09:30", "10:45", "BERG 151", 52),
    ]),
    _course("psychology", "PSYC2235", "Health Psychology", 3, [
        _section("PSYC2235-01", "Megan Brianna Long", "MW", "17:00", "18:15", "MAXY 203", None),
        _section("PSYC2235-02", "Gayathri Herath", "TR", "08:00", "09:15", "HARI 231", 55),
    ]),
    _course("psychology", "PSYC2280", "Psychological Psychology", 3, [
        _section("PSYC2280-01", "Matthew LaClair", "MW", "14:00", "15:15", "HARI 117", 40),
        _section("PSYC2280-02", "Matthew LaClair", "MW", "15:30", "16:45", "HARI 117", 40),
        _section("PSYC2280-03", "Kimberly Craig", "MW", "12:30", "13:45", "MAXY 203", 58),
    ]),
    _course("psychology", "PSYC2336", "Abnormal Psychology", 3, [
        _section("PSYC2336-01", "Sophia Fisk", "MW", "15:30", "16:45", "KAPL 202", 71),
        _section("PSYC2336-02", "Sophia Fisk", "MW", "17:00", "18:15", "HARI 231", 71),
        _section("PSYC2336-03", "Gyna M. Grant", "MW", "17:00", "18:15", "HARI 117", None),
        _section("PSYC2336-04", "Gyna M. Grant", "TR", "15:30", "16:45", "HARI 231", None),
        _section("PSYC2336-05", "Rachel Torello", "TR", "14:00", "15:30", "TBA", 87),
    ]),
]

SECTIONS = {
    section["id"]: section
    for course in COURSES
    for section in course["sections"]
}

_MAJOR_IDS = {major["id"] for major in MAJORS}
_seen_ids = set()
for _course_row in COURSES:
    if _course_row["major"] not in _MAJOR_IDS:
        raise ValueError(f"Unknown major {_course_row['major']}")
    for _section_row in _course_row["sections"]:
        if _section_row["id"] in _seen_ids:
            raise ValueError(f"Duplicate section id {_section_row['id']}")
        _seen_ids.add(_section_row["id"])
        if _section_row["start_min"] is None:
            if _section_row["days"] or _section_row["end_min"] is not None:
                raise ValueError(f"{_section_row['id']} has a partial meeting time")
            continue
        if not (8 * 60 <= _section_row["start_min"] < _section_row["end_min"] <= 22 * 60):
            raise ValueError(f"{_section_row['id']} is outside 8:00 AM-10:00 PM")
        if not _section_row["days"] or any(day not in "MTWRF" for day in _section_row["days"]):
            raise ValueError(f"{_section_row['id']} has an invalid day")


def major_by_id(major_id):
    for major in MAJORS:
        if major["id"] == major_id:
            return major
    return None


def courses_for_major(major_id):
    return [course for course in COURSES if course["major"] == major_id]