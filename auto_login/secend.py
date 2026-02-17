import json
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging
import time

class AdvancedLoginBot:
    def __init__(self, config_file='config.json'):
        """
        Initialize bot with configuration
        """
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('bot.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        # Load configuration
        self.config = self.load_config(config_file)
        
        # Initialize driver
        self.driver = None
        self.setup_driver()
    
    def load_config(self, config_file):
        """Load configuration from JSON file"""
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                return json.load(f)
        else:
            # Default configuration
            default_config = {
                "websites": [
                    {
                        "name": "Example Site",
                        "url": "https://www.manageengine.com/log-management/demo.html",
                        "username": "user@example.com",
                        "password": "password123",
                        "selectors": {
                            "username": "input[name='email']",
                            "password": "input[name='password']",
                            "submit": "button[type='submit']",
                            "success": ".dashboard"
                        }
                    }
                ],
                "settings": {
                    "headless": False,
                    "timeout": 10,
                    "retry_attempts": 3
                }
            }
            
            # Save default config
            with open(config_file, 'w') as f:
                json.dump(default_config, f, indent=4)
            
            return default_config
    
    def setup_driver(self):
        """Configure and setup Chrome driver"""
        options = webdriver.ChromeOptions()
        
        if self.config['settings'].get('headless', False):
            options.add_argument('--headless')
        
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Add user agent to appear more human
        options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        self.driver = webdriver.Chrome(options=options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        self.wait = WebDriverWait(self.driver, self.config['settings'].get('timeout', 10))
    
    def login_to_website(self, website):
        """Login to a specific website"""
        self.logger.info(f"Attempting to login to {website['name']}")
        
        for attempt in range(self.config['settings'].get('retry_attempts', 3)):
            try:
                # Navigate to login page
                self.driver.get(website['url'])
                time.sleep(2)
                
                # Fill username
                username_field = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, website['selectors']['username']))
                )
                username_field.clear()
                username_field.send_keys(website['username'])
                
                # Fill password
                password_field = self.driver.find_element(By.CSS_SELECTOR, website['selectors']['password'])
                password_field.clear()
                password_field.send_keys(website['password'])
                
                # Click submit
                submit_btn = self.driver.find_element(By.CSS_SELECTOR, website['selectors']['submit'])
                submit_btn.click()
                
                # Wait for success element
                if 'success' in website['selectors']:
                    self.wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, website['selectors']['success']))
                    )
                    self.logger.info(f"✓ Successfully logged in to {website['name']}")
                    return True
                
            except TimeoutException:
                self.logger.warning(f"Timeout on attempt {attempt + 1} for {website['name']}")
                if attempt == self.config['settings'].get('retry_attempts', 3) - 1:
                    self.logger.error(f"✗ Failed to login to {website['name']} after {attempt + 1} attempts")
                else:
                    time.sleep(2)
                    continue
                    
            except Exception as e:
                self.logger.error(f"Error during login to {website['name']}: {str(e)}")
                return False
        
        return False
    
    def run_all_logins(self):
        """Login to all configured websites"""
        try:
            for website in self.config['websites']:
                self.login_to_website(website)
                time.sleep(3)  # Delay between logins
                
        except KeyboardInterrupt:
            self.logger.info("Bot stopped by user")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.driver:
            self.driver.quit()
            self.logger.info("Browser closed")

# Example usage
if __name__ == "__main__":
    bot = AdvancedLoginBot()
    bot.run_all_logins()