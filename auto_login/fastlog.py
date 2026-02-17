from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class AutoLoginBot:
    def __init__(self, driver_path=None):
        """
        Initialize the bot with Chrome driver
        """
        options = webdriver.ChromeOptions()
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        if driver_path:
            self.driver = webdriver.Chrome(executable_path=driver_path, options=options)
        else:
            self.driver = webdriver.Chrome(options=options)
        
        self.wait = WebDriverWait(self.driver, 10)
    
    def login(self, url, username, password, username_field, password_field, submit_button):
        """
        Generic login function
        """
        try:
            # Navigate to the login page
            self.driver.get(url)
            time.sleep(2)
            
            # Find and fill username field
            username_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, username_field))
            )
            username_input.send_keys(username)
            
            # Find and fill password field
            password_input = self.driver.find_element(By.CSS_SELECTOR, password_field)
            password_input.send_keys(password)
            
            # Click submit button
            submit_btn = self.driver.find_element(By.CSS_SELECTOR, submit_button)
            submit_btn.click()
            
            print("Login successful!")
            time.sleep(5)  # Wait to see the result
            
        except Exception as e:
            print(f"Login failed: {str(e)}")
    
    def close(self):
        """Close the browser"""
        self.driver.quit()

# Example usage
if __name__ == "__main__":
    # Initialize bot
    bot = AutoLoginBot()
    
    # Login to a website (replace with actual selectors)
    bot.login(
        url="https://www.manageengine.com/log-management/demo.html",
        username="demo",
        password="password1234",
        username_field="#username",  # CSS selector
        password_field="#password",  # CSS selector
        submit_button="button[type='submit']"  # CSS selector
    )
    
    # Close the browser
    bot.close()