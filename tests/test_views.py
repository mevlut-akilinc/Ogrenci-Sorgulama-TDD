"""Hazır ilk adım: S1'in yalnızca sayfa başlığı beklentisi.

S1'in diğer kontrollerini ve sonraki senaryoların testlerini siz ekleyiniz.
"""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def get_html(client, params=None):
    response = client.get("/", params or {})
    assert response.status_code == 200
    return response.content.decode("utf-8")


# --- S1 ---

def test_s1_form_uses_get_on_root(client):
    html = get_html(client)
    assert '<form method="get" action="/"' in html


def test_s1_student_no_input(client):
    html = get_html(client)
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    # required olursa tarayıcı boş sorguyu sunucuya göndermez.
    assert "required" not in html


def test_s1_search_button(client):
    html = get_html(client)
    assert 'id="search-button"' in html


def test_s1_guidance_message(client):
    html = get_html(client)
    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html


def test_s1_no_result_card(client):
    html = get_html(client)
    assert 'id="student-result"' not in html


# --- S2 ---

def test_s2_shows_found_student(client):
    html = get_html(client, {"student_no": "20260001"})
    assert "Öğrenci bulundu." in html
    assert 'id="student-result"' in html
    assert '<span id="result-student-no">20260001</span>' in html
    assert '<span id="result-full-name">Ada Deniz</span>' in html


# --- S3 ---

def test_s3_shows_ege_kaya_not_first_record(client):
    html = get_html(client, {"student_no": "20260002"})
    assert '<span id="result-student-no">20260002</span>' in html
    assert '<span id="result-full-name">Ege Kaya</span>' in html
    assert "Ada Deniz" not in html


# --- S4 ---

def test_s4_unknown_number_shows_not_found(client):
    html = get_html(client, {"student_no": "99999999"})
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html


# --- S6 ---

def test_s6_empty_query_shows_prompt_without_card(client):
    html = get_html(client, {"student_no": ""})

    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html