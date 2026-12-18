"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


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



    def message_text(self):
        return self.browser.find_element(By.ID, "search-message").text

    def result_cards(self):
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
