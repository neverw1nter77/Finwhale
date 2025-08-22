import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Base.base_class import Base
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class Login_page(Base):
    url: str = 'https://priority.finwhale.ru/'

    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.driver: WebDriver = driver

    # Локаторы
    signup_button_main: str = '//div[@class="banner__button"]'
    retailer_option: str = "//div[contains(text(), 'СТО/Розница/Интернет-магазин/Мелкий ОПТ')]"
    input_inn: str = "//input[@placeholder='ИНН*']"
    inn_dropdown_option: str = "//div[contains(text(), '7714444004 - ООО \"БАЗА ГРУПП\"')]"
    checkbox_same_address: str = "//label[.//div[contains(text(),'Совпадает с юридическим')]]//span[@class='checkbox__point']"
    segment_dropdown: str = "//p[text()='Сегмент*']/ancestor::div[contains(@class, 'select')]"
    last_name: str = '//input[@id="last_name"]'
    first_name: str = '//input[@id="first_name"]'
    sur_name: str = '//input[@id="sur_name"]'
    phone: str = '//input[@id="phone"]'
    email: str = '//input[@id="email"]'
    segment_dist: str = "//p[text()='Дистрибьютор*']/ancestor::div[contains(@class, 'select')]"
    regist_agree_checkbox: str = "//label[.//div[contains(text(),'Согласен зарегистрироваться без Сейлз-менеджера')]]//span[@class='checkbox__point']"
    personal_conf_checkbox: str = "//label[.//div[contains(text(),' Я ')]]//span[@class='checkbox__point']"
    register_button: str = "//div[contains(@class, 'tab-modal__content')]//button[.//p[text()='Зарегистрироваться'] and not(ancestor::div[contains(@style, 'display: none')])]"

    # Действия
    def click_signup_button_main(self) -> None:
        WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.signup_button_main))
        ).click()
        print("Нажата кнопка 'Зарегистрироваться' на главной странице")

    def select_retailer_option(self) -> None:
        element: WebElement = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.retailer_option))
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)
        element.click()
        print("Выбран вариант 'СТО/Розница/Интернет-магазин/Мелкий ОПТ'")

    def enter_inn_with_dropdown(self, inn: str) -> None:
        print("Начат ввод ИНН")

        inn_field: WebElement = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.input_inn))
        )
        inn_field.clear()
        inn_field.send_keys(inn)
        print(f"Введён ИНН: {inn}")

        dropdown_option: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@class='input-search__options']//li[contains(text(),'ООО \"БАЗА ГРУПП\"')]"))
        )
        dropdown_option.click()
        print("Выбрана компания из выпадающего списка")

    def click_same_address_checkbox(self) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.checkbox_same_address))
        )
        element.click()
        print("Нажат чекбокс 'Совпадает с юридическим'")

    def select_segment(self) -> None:
        time.sleep(1)
        self.driver.find_element(By.XPATH, self.segment_dropdown).click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//span[text()='Розничный магазин (Розница)']").click()
        print("Выбран сегмент 'Розничный магазин (Розница)'")

    def enter_last_name(self, last_name: str) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.last_name))
        )
        element.clear()
        element.send_keys(last_name)
        print(f"Введена фамилия: {last_name}")

    def enter_first_name(self, first_name: str) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.first_name))
        )
        element.clear()
        element.send_keys(first_name)
        print(f"Введено имя: {first_name}")

    def enter_sur_name(self, sur_name: str) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.sur_name))
        )
        element.clear()
        element.send_keys(sur_name)
        print(f"Введено отчество: {sur_name}")

    def enter_phone(self, phone: str) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.phone))
        )
        element.clear()
        element.send_keys(phone)
        print(f"Введён телефон: {phone}")

    def enter_email(self, email: str) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.email))
        )
        element.clear()
        element.send_keys(email)
        print(f"Введён email: {email}")

    def select_dist(self) -> None:
        time.sleep(1)
        self.driver.find_element(By.XPATH, self.segment_dist).click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//span[text()='АВТОДОМ']").click()
        print("Выбран дистрибьютор 'АВТОДОМ'")

    def click_regist_agree_checkbox(self) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.regist_agree_checkbox))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
        print("Нажат чекбокс 'Согласен зарегистрироваться без Сейлз-менеджера'")

    def click_personal_conf_checkbox(self) -> None:
        element: WebElement = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.personal_conf_checkbox))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
        print("Нажат чекбокс согласия на обработку персональных данных")

    def click_register_button(self) -> None:
        element: WebElement = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.register_button))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1)
        try:
            element.click()
            print("Нажата кнопка 'Зарегистрироваться'")
        except:
            self.driver.execute_script("arguments[0].click();", element)
            print("Нажата кнопка Зарегистрироваться")

    def assert_inn_already_registered(self) -> None:
        expected_text = "Компания с указанным ИНН уже существует"
        message: WebElement = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, f"//*[contains(text(), '{expected_text}')]"))
        )
        assert expected_text in message.text, f"Ожидаемый текст '{expected_text}' не найден!"
        print(f"Проверка пройдена: сообщение '{expected_text}' отображается на странице")

    def registration_happy_path(self) -> None:
        self.driver.get(self.url)
        self.driver.maximize_window()
        time.sleep(1)
        self.click_signup_button_main()
        time.sleep(2)
        self.select_retailer_option()
        time.sleep(1)
        self.enter_inn_with_dropdown("7714444004")
        time.sleep(1)
        self.click_same_address_checkbox()
        time.sleep(1)
        self.select_segment()
        self.enter_last_name("Иванов")
        self.enter_first_name("Данил")
        self.enter_sur_name("Сергеевич")
        self.enter_phone("+79991234567")
        self.enter_email("randommail@example.com")
        self.select_dist()
        time.sleep(1)
        self.click_regist_agree_checkbox()
        self.click_personal_conf_checkbox()
        self.click_register_button()
        time.sleep(1)
        self.assert_inn_already_registered()
        print("Процесс заполнения формы регистрации завершён")
