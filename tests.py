"""
Tests for the TaskAI study scheduler.

Run with:  python tests.py
"""

from drafter import *
from bakery import assert_equal

# Prevent the dev server from starting while tests import main.
get_main_server().configuration.skip = True

from main import State, Course, parse_course_csv, get_semester_dates_from_csv


# --- CSV parsing: simple "Name, Credits, Days, Time" format ---
simple_csv = "Course Name,Credits,Days,Time\nCISC181,3,MWF,9:00 AM - 9:50 AM"
courses, errors = parse_course_csv(simple_csv)
assert_equal(courses, [Course(name="CISC181", credits=3, days="MWF", time="9:00 AM - 9:50 AM")])
assert_equal(errors, [])

# --- CSV parsing: rows missing required fields are reported, not silently dropped ---
bad_csv = "Course Name,Credits,Days,Time\n,3,MWF,9:00 AM - 9:50 AM"
courses, errors = parse_course_csv(bad_csv)
assert_equal(courses, [])
assert_equal(len(errors), 1)

# --- Semester dates are extracted from the WebReg/calendar export format ---
webreg_csv = (
    "Subject,Start Date,Start Time,End Date,End Time,All Day Event,Location\n"
    "CISC210,01/12/2026,9:35 AM,01/12/2026,10:55 AM,False,Gore Hall\n"
    "CISC210,05/01/2026,9:35 AM,05/01/2026,10:55 AM,False,Gore Hall"
)
start, end = get_semester_dates_from_csv(webreg_csv)
assert_equal(start, "2026-01-12")
assert_equal(end, "2026-05-01")

print("All tests passed.")
