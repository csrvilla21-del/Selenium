from selenium import webdriver
import pytest


class TestSample():
    @pytest.fixture()  # Manera de hacer un fixture utilizado por varios tests
    def test_setup(self):
        global driver
        print("Setting up the module...")
        driver = webdriver.Chrome()
        driver.implicitly_wait(10)  # seconds
        driver.maximize_window()
        yield
        print("Tearing down the module...")
        driver.close()
        driver.quit()

    def test_login(self, test_setup):
        print("Running login test...")
        driver.get(
            "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        driver.find_element("name", "username").send_keys("Admin")
        driver.find_element("name", "password").send_keys("admin123")
        driver.find_element("xpath", "//button[@type='submit']").click()
        x = driver.title
        assert x == "OrangeHRM"  # expected to fail

    # cuado solo es un test se ejecuta solamente una vez el cierre
    # def test_teardown():
    #    print("Tearing down the module...")
    #    driver.close()
    #    driver.quit()
