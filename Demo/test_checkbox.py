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

    # accesar a la pagina de checkboxes
    driver.find_element("link text", "Checkboxes").click()

    title = driver.find_element("tag name", "h3").text
    # probar el titulo de los checkboxes
    assert title == "Checkboxes", "Title does not match"

    # identificar el elemento que contine los checkboxes
    checkbox_elements = driver.find_element("id", "checkboxes")
    # poner el texto de las opciones de los checkboxes en una lista
    text = checkbox_elements.text.split("\n")
    # probar el texto de los checkboxes
    assert text[0] == "checkbox 1", "First checkbox text mismatch"
    assert text[1] == "checkbox 2", "Second checkbox text mismatch"

    chkbx_1 = driver.find_element(By.XPATH, '//*[@id="checkboxes"]/input[1]')
    chkbx_2 = driver.find_element(By.XPATH, '//*[@id="checkboxes"]/input[2]')
    # probar si cada checkbox esta seleccionado o no
    assert not chkbx_1.is_selected(), "Checkbox 1 should be unchecked"
    assert chkbx_2.is_selected(), "Checkbox 2 should be checked"

    # seleccionar y deseleccionar los checkboxes y probar su estado
    chkbx_1.click()
    assert chkbx_1.is_selected(), "Checkbox 1 should be checked now"

    chkbx_2.click()
    assert not chkbx_2.is_selected(), "Checkbox 2 should be unchecked now"

    chkbx_1.click()
    chkbx_2.click()
    assert not chkbx_1.is_selected(), "Checkbox 1 should be unchecked now"
    assert chkbx_2.is_selected(), "Checkbox 2 should be checked now"
