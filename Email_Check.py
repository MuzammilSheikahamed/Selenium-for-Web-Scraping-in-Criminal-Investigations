import pandas as pd
import streamlit as st
import concurrent.futures
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time
from validate_email_address import validate_email

st.title("🔍 Email Availability Checker")
st.write("Enter emails to check if they are registered on various platforms.")

# Streamlit Form Input
with st.form(key="email_form"):
    emails_input = st.text_area("Enter Emails (one per line)", placeholder="example@example.com\nanother@example.com")
    submit_button = st.form_submit_button(label="Check Availability")


# Email validation function
def is_valid_email(email):
    return validate_email(email)


# Function to initialize WebDriver
def get_driver():
    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)


# MakeMyTrip Email Checking Logic
def check_makemytrip_email(email):
    driver = get_driver()

    try:
        driver.get("https://www.makemytrip.com/")
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.TAG_NAME, 'body')))

        # Close popups if present
        try:
            WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.XPATH, "//span[@data-cy='closeModal']"))).click()
        except TimeoutException:
            pass  # No popups to close

        # Open login modal
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//li[@data-cy='account']"))).click()
        time.sleep(2)

        # Click "Sign in with Email"
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//img[@alt='signInByMailButton']"))).click()
        time.sleep(2)

        # Enter email
        email_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Email Address']")))
        email_field.clear()
        email_field.send_keys(email)
        time.sleep(2)

        # Click "Continue"
        continue_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Continue')]")))
        driver.execute_script("arguments[0].click();", continue_button)
        time.sleep(3)

        # Check if "Verify & Create Account" button appears (new user)
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, "//button[@data-cy='verifyAndCreate']")))
            return "new_user"
        except TimeoutException:
            return "existing_user"

    except Exception as e:
        print(f"MakeMyTrip Error: {e}")
        return "error"

    finally:
        driver.quit()


# General Function to Check Email on Websites
def check_website(email, website):
    if not is_valid_email(email):
        return None, [], []

    if website["name"] == "MakeMyTrip":
        status = check_makemytrip_email(email)
        return website["name"], ([email] if status == "existing_user" else []), ([email] if status == "new_user" else [])

    driver = get_driver()
    try:
        print(f"Checking email '{email}' on {website['name']}...")

        driver.get(website["url"])
        time.sleep(2)

        try:
            email_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located(website["email_locator"]))

            # Scroll into view and interact
            driver.execute_script("arguments[0].scrollIntoView();", email_input)
            time.sleep(1)
            email_input.click()
            time.sleep(0.5)

            # Enter email character by character
            for char in email:
                email_input.send_keys(char)
                time.sleep(0.1)

            time.sleep(1)

            # Special handling for Reddit (button disabled initially)
            if website["name"] == "Reddit":
                submit_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located(website["submit_locator"]))
                if submit_button.get_attribute("disabled"):
                    driver.execute_script("arguments[0].removeAttribute('disabled');", submit_button)
                    time.sleep(0.5)

            # Click Submit button
            if website["submit_locator"]:
                submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(website["submit_locator"]))
                submit_button.click()
            else:
                email_input.submit()

            time.sleep(5)

            # Check for error message
            if website.get("error_locator"):
                try:
                    WebDriverWait(driver, 5).until(EC.presence_of_element_located(website["error_locator"]))
                    return website["name"], [], [email]  # Email is unavailable
                except TimeoutException:
                    return website["name"], [email], []  # Email is available

        except TimeoutException:
            print(f"Email field not found for {website['name']}")
            return website["name"], [], []

    except Exception as e:
        print(f"Error checking {website['name']}: {e}")
        return website["name"], [], []
    finally:
        driver.quit()


# Website Configurations
websites = [
    {
        "name": "MakeMyTrip", 
     "url": "https://www.makemytrip.com/", 
     "email_locator": None, 
     "submit_locator": None, 
     "error_locator": None},

    {
        "name": "Reddit", 
     "url": "https://www.reddit.com/password", 
     "email_locator": (By.NAME, "identifier"), 
     "submit_locator": (By.ID, "auth-password-recovery-primary-cta"), 
     "error_locator": (By.XPATH, "//div[contains(text(), \"We couldn't find an account for that email address.\")]")},
    
    # {
    #     'name': 'Spotify',
    #     'url': 'https://www.spotify.com/in-en/signup/',
    #     'email_locator': (By.ID, 'username'),
    #     'submit_locator': None,  
    #     'error_locator': (By.XPATH, "//div[@data-encore-id='banner']//span[contains(@class, 'Message-sc-15vkh7g-0')]")
    # },
    {
        'name': 'Pinterest',
        'url': 'https://in.pinterest.com/login/',
        'email_locator': (By.ID, 'email'),
        'submit_locator': None,
        'error_locator': (By.XPATH, "//div[contains(text(), 'The email you entered does not belong to any account.')]")
    },
    {
        'name': 'Instagram',
        'url': 'https://www.instagram.com/accounts/password/reset/?hl=en',
        'email_locator': (By.NAME, 'cppEmailOrUsername'),
        'submit_locator': None,
        'error_locator': (By.XPATH, "//div[contains(text(), 'No users found')]")
    }
]

if submit_button:
    emails_to_check = [email.strip() for email in emails_input.split("\n") if email.strip()]

    available_accounts = {}
    unavailable_accounts = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        future_to_email = {executor.submit(check_website, email, website): (email, website["name"]) for email in emails_to_check for website in websites}

        for future in concurrent.futures.as_completed(future_to_email):
            website_name, available, unavailable = future.result()
            if website_name:
                available_accounts.setdefault(website_name, []).extend(available)
                unavailable_accounts.setdefault(website_name, []).extend(unavailable)

    st.subheader("✅ Available Accounts")
    for website, accounts in available_accounts.items():
        if accounts:
            st.markdown(f"**{website}:** {', '.join(accounts)}")

    st.subheader("❌ Unavailable Accounts")
    for website, accounts in unavailable_accounts.items():
        if accounts:
            st.markdown(f"**{website}:** {', '.join(accounts)}")

    st.subheader("📊 Data Overview")
    df = pd.DataFrame.from_dict(available_accounts, orient="index").transpose()
    st.write(df)