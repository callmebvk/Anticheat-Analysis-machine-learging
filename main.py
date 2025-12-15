from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()  # needs ChromeDriver installed
driver.get("https://typespeedai.com/")

# Find the text to type
text_element = driver.find_element(By.CSS_SELECTOR, ".text-to-type")
text_to_type = text_element.text

# Find the input field
input_element = driver.find_element(By.CSS_SELECTOR, "input.typing-input")

# Type character by character
for ch in text_to_type:
    input_element.send_keys(ch)
    time.sleep(0.03)  # delay between keystrokes
