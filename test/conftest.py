import pytest 
from selenium import webdriver 
from utils.LoginPage import login 

@pytest.fixture 
def driver():
    # Configuracion para abrir chrome en modo incognita 
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options= options)

    yield driver 

    driver.quit()

@pytest.fixture
def login_in_driver(driver):
        login(driver)
        return driver 