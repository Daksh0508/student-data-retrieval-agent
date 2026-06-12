"""
fetch_student.py — Tool used by the data_loader agent.

Reads student records from a local JSON file in the data/ folder.
Also give the data as a plain text and not as is in the JSON file. This is to make it easier for the user to read and understand the data.
No cloud, no credentials, no environment variables needed.
"""

import json
import os

# ---------------------------------------------------------------------------
# Path to the local data file.
# __file__ is this script's location (tools/fetch_student.py).
# We go one level up (..) to reach the project root, then into data/.
# This means it works regardless of which directory you run the project from.
# ---------------------------------------------------------------------------
_DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "students_mock.json")


def fetch_student_record(student_id: str) -> dict:
    """
    Fetch a single student's complete record from the local data file.

    Args:
        student_id: The unique ID of the student (e.g. "S001").

    Returns:
        A dict with the student's full data, or an error dict if not found.
    """
    try:
        with open(_DATA_FILE, "r") as f:
            all_students: dict = json.load(f)

    except FileNotFoundError:
        return {
            "error": "data_file_not_found",
            "message": f"Could not find data file at: {os.path.abspath(_DATA_FILE)}",
        }
    except json.JSONDecodeError as e:
        return {
            "error": "data_file_invalid_json",
            "message": f"students_mock.json is not valid JSON: {e}",
        }

    if student_id not in all_students:
        return {
            "error": "not_found",
            "student_id": student_id,
            "message": f"No student found with ID '{student_id}'. Available IDs: {list(all_students.keys())}",
        }

    data = all_students[student_id]
    data["student_id"] = student_id  # always attach the ID to the record
    return data