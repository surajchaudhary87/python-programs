
from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome
driver = webdriver.Chrome()

# Open website
driver.get("https://www.python.org")

# Print page title
print("Page Title:", driver.title)

# Find heading
heading = driver.find_element(By.TAG_NAME, "h1")

print("Heading:", heading.text)

# Close browser
driver.quit()
