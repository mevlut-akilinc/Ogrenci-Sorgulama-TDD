"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    # --- yardımcılar ---

    def search_for(self, student_no):
        box = self.browser.find_element(By.ID, "student-no")
        box.clear()
        box.send_keys(student_no)
        self.browser.find_element(By.ID, "search-button").click()

    def message_text(self):
        return self.browser.find_element(By.ID, "search-message").text

    def wait_for_message(self, text):
        def _check(b):
            try:
                return self.message_text() == text
            except StaleElementReferenceException:
                return False

        self.wait.until(_check)

    def result_cards(self):
        # Gizli bir kart da DOM'da kaldığı sürece bu listeye girer.
        return self.browser.find_elements(By.ID, "student-result")

    # --- S1 ---

    def test_s1_initial_page(self):
        self.browser.get(self.base_url + "/")

        self.assertEqual(
            self.browser.find_element(By.TAG_NAME, "h1").text, "Öğrenci Sorgulama"
        )
        self.assertTrue(self.browser.find_element(By.ID, "student-no").is_displayed())
        self.assertTrue(self.browser.find_element(By.ID, "search-button").is_displayed())
        self.assertEqual(self.message_text(), "Öğrenci numarası giriniz.")
        self.assertEqual(self.result_cards(), [])

    # --- S2 ---

    def test_s2_search_from_initial_page(self):
        self.browser.get(self.base_url + "/")
        self.assertEqual(self.result_cards(), [])

        self.browser.find_element(By.ID, "student-no").send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        card = self.wait.until(
            EC.visibility_of_element_located((By.ID, "student-result"))
        )
        self.assertEqual(card.find_element(By.ID, "result-student-no").text, "20260001")
        self.assertEqual(card.find_element(By.ID, "result-full-name").text, "Ada Deniz")
        self.assertEqual(self.message_text(), "Öğrenci bulundu.")

    # --- S4 ---

    def test_s4_unknown_number(self):
        self.browser.get(self.base_url + "/")

        self.browser.find_element(By.ID, "student-no").send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"), "Öğrenci bulunamadı."
            )
        )
        self.assertEqual(self.result_cards(), [])

    # --- S7 ---

    def test_s7_consecutive_searches_update_result(self):
        self.browser.get(self.base_url + "/")

        self.search_for("20260001")
        self.wait_for_message("Öğrenci bulundu.")
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz"
        )

        self.search_for("20260002")

        # İki aramada da aynı mesaj çıkıyor, bu yüzden adın değişmesini bekliyoruz.
        def _name_is_ege(b):
            try:
                return b.find_element(By.ID, "result-full-name").text == "Ege Kaya"
            except StaleElementReferenceException:
                return False

        self.wait.until(_name_is_ege)
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260002"
        )

        self.search_for("99999999")
        self.wait_for_message("Öğrenci bulunamadı.")
        self.assertEqual(self.result_cards(), [])

    # -- E1 ---

    def test_e1_number_with_spaces_finds_student(self):
        self.browser.get(self.base_url)

        self.search_for("  20260001  ")

        self.wait_for_message("Öğrenci bulundu.")
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz")
