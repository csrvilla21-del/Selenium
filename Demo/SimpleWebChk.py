from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PIL import Image

import time
import pytest

driver = webdriver.Chrome()
driver.implicitly_wait(10)  # seconds
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/")


# driver.find_element(
#    "xpath", '//*[@id="content"]/ul/li[6]/a').click()

driver.find_element("link text", "Checkboxes").click()

title = driver.find_element("tag name", "h3").text
assert title == "Checkboxes", "Title does not match"

# checkbox_element = driver.find_element("id", "checkboxes")
checkbox_elements = driver.find_element("id", "checkboxes")
# text1 = driver.find_element(
#    By.XPATH, '//*[@id="checkboxes"]/input[1]')
text = checkbox_elements.text.split("\n")
assert text[0] == "checkbox 1", "First checkbox text mismatch"
assert text[1] == "checkbox 2", "Second checkbox text mismatch"

chkbx_1 = driver.find_element(By.XPATH, '//*[@id="checkboxes"]/input[1]')
chkbx_2 = driver.find_element(By.XPATH, '//*[@id="checkboxes"]/input[2]')

assert not chkbx_1.is_selected(), "Checkbox 1 should be unchecked"
assert chkbx_2.is_selected(), "Checkbox 2 should be checked"

chkbx_1.click()
assert chkbx_1.is_selected(), "Checkbox 1 should be checked now"

chkbx_2.click()
assert not chkbx_2.is_selected(), "Checkbox 2 should be unchecked now"

chkbx_1.click()
chkbx_2.click()
assert not chkbx_1.is_selected(), "Checkbox 1 should be unchecked now"
assert chkbx_2.is_selected(), "Checkbox 2 should be checked now"

input("oprtima cualquier tecla para continuar")

print("Tearing down the module...")
driver.close()
driver.quit()
