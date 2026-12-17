from student_data import STUDENTS
from student_search import find_student


# --- S2 ---

def test_s2_finds_ada_deniz():
    result = find_student(STUDENTS, "20260001")
    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}
