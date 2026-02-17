import pyotp
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TwoFactorLoginBot:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def login_with_2fa(self, url, username, password, totp_secret, 
                       username_selector, password_selector, submit_selector, 
                       totp_selector):
        """
        Login with 2FA using TOTP
        """
        try:
            # Navigate to login page
            self.driver.get(url)
            time.sleep(2)
            
            # Fill credentials
            username_field = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, username_selector))
            )
            username_field.send_keys(username)
            
            password_field = self.driver.find_element(By.CSS_SELECTOR, password_selector)
            password_field.send_keys(password)
            
            # Submit credentials
            submit_btn = self.driver.find_element(By.CSS_SELECTOR, submit_selector)
            submit_btn.click()
            
            # Wait for 2FA field
            totp_field = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, totp_selector))
            )
            
            # Generate TOTP code
            totp = pyotp.TOTP(totp_secret)
            totp_code = totp.now()
            
            # Enter TOTP code
            totp_field.send_keys(totp_code)
            
            # Submit 2FA
            submit_2fa = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            submit_2fa.click()
            
            print("2FA login successful!")
            return True
            
        except Exception as e:
            print(f"2FA login failed: {str(e)}")
            return False

# Example usage
"""
bot = TwoFactorLoginBot(driver)
bot.login_with_2fa(
    url="https://example.com/login",
    username="user@example.com",
    password="password123",
    totp_secret="YOUR_TOTP_SECRET",  # Get from 2FA setup
    username_selector="#username",
    password_selector="#password",
    submit_selector="button[type='submit']",
    totp_selector="#totp-code"
)
"""