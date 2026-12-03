from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
import pytest


@pytest.fixture()  # Manera de hacer un fixture utilizado por varios tests
def test_setup():
    global driver
    print("Setting up...")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)  # seconds
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/")
    yield
    print("Tearing down the module...")
    driver.close()
    driver.quit()


def test_droplist_1(test_setup):
    print("Running droplist test1")

    driver.find_element("link text", "Dropdown").click()

    dropdown_element = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "dropdown"))
    )

    select = Select(dropdown_element)
    select.select_by_index(1)

    time.sleep(3)

    selected_option = select.first_selected_option
    assert selected_option.text == "Option 1", "Dropdown selection failed!"


def test_droplist_2(test_setup):
    print("Running droplist test2...")

    # select to go to the droplist page (link)
    driver.find_element("link text", "Dropdown").click()

    # probar el titulo del dropdown list
    dropdown_title = driver.find_element("tag name", "h3").text
    assert dropdown_title == "Dropdown List", "Dropdown title mismatch"

    # find the droplist element
    dropdown_element = driver.find_element(By.ID, "dropdown")

    # select the option 1 of the droplist element
    select = Select(dropdown_element)

    # probar texto primera opcion
    assert select.first_selected_option.text == "Please select an option", "First option text mismatch"
    # porbar la primera opcion esta desahalitada
    first_option_inhibited = select.first_selected_option.get_attribute(
        "disabled")
    assert first_option_inhibited, "First option should be disabled"

    # seleccionar segunda opcion
    select.select_by_index(2)
    # probar texto segunda opcion
    assert select.first_selected_option.text == "Option 2", "Second option text mismatch"

    time.sleep(3)

    # make the test of the selection of the droplist
    selected_option = select.first_selected_option
    assert selected_option.text == "Option 2", "Dropdown selection failed!"
