from student_data import STUDENTS
from student_search import find_student


# --- S2 ---

def test_s2_finds_ada_deniz():
    result = find_student(STUDENTS, "20260001")
    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}

# --- S3 ---

def test_s3_finds_ege_kaya_not_first_record():
    result = find_student(STUDENTS, "20260002")
    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


# --- S4 ---

def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None

# --- S5 ---

def test_s5_partial_number_does_not_match():
    assert find_student(STUDENTS, "2026") is None

# --- S6 ---
def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None
