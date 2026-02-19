# Example main file for Selenium WebDriver with Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


chrome_options = Options()
chrome_options.add_experimental_option("detach", True)  # Keep browser open after script ends


try:
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
       
    driver.get("https://www.example.com")
       
    input("Press Enter to close the browser...")
    
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    
    if 'driver' in locals():
        driver.quit()
