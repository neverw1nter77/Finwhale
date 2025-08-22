from Pages.login_page import Login_page
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


def test_happy_path():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install()))

    print("Start test")

    positive_test = Login_page(driver)
    positive_test.registration_happy_path()

