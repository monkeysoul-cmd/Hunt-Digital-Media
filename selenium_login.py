import time
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def generate_random_email():
    domain = "example.com"
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{username}@{domain}"

def generate_random_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=12))

def run_automation():
    options = webdriver.ChromeOptions()
   
    print("Launching Chrome...")
    driver = webdriver.Chrome(options=options)
    
    try:
        url = "http://localhost:8000/login"
        print(f"Navigating to: {url}")
        driver.get(url)
        
        # Wait for email input to be present
        wait = WebDriverWait(driver, 10)
        email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
        password_field = driver.find_element(By.ID, "password")
        login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        
        fake_email = generate_random_email()
        fake_pass = generate_random_password()
        
        print(f"Filing creds - Email: {fake_email}")
        email_field.clear()
        email_field.send_keys(fake_email)
        
        print(f"Filing creds - Password: {fake_pass}")
        password_field.clear()
        password_field.send_keys(fake_pass)
        
        time.sleep(1.5)  # pause to see inputs
        
        print("Submitting...")
        login_btn.click()
        
        time.sleep(3) 
        print(f"Reached URL: {driver.current_url}")
        
    except Exception as e:
        print(f"Error: {e}")
        
    finally:
        print("Closing browser...")
        driver.quit()

if __name__ == "__main__":
    run_automation()
