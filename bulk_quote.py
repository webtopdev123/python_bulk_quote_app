import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# -----------------------
# CONFIG
# -----------------------
URL = "https://warriorsofafricasafari.com/tour-builder"

names = ["John Doe", "Alice Smith", "Robert King", "Emma Brown"]
phones = ["+1234567890", "+1987654321", "+1122334455"]

# -----------------------
# SETUP DRIVER
# -----------------------
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

wait = WebDriverWait(driver, 20)

# -----------------------
# FUNCTION: COMPLETE FLOW
# -----------------------
def submit_quote(index):
    driver.get(URL)

    # Wait for page load (Nuxt hydration)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(4)

    try:
        # -----------------------
        # STEP NAVIGATION (multi-step form)
        # -----------------------
        for step in range(5):
            try:
                next_btn = wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Next')]"))
                )
                next_btn.click()
                time.sleep(2)
            except:
                break

        # -----------------------
        # FINAL FORM
        # -----------------------
        name_input = wait.until(EC.presence_of_element_located((By.ID, "name")))
        email_input = driver.find_element(By.ID, "email")
        phone_input = driver.find_element(By.ID, "phone")

        # Generate unique email
        email = f"user{index}_{random.randint(1000,9999)}@mail.com"

        # Fill form
        name_input.clear()
        name_input.send_keys(random.choice(names))

        email_input.clear()
        email_input.send_keys(email)

        phone_input.clear()
        phone_input.send_keys(random.choice(phones))

        # -----------------------
        # WAIT FOR ENABLE BUTTON
        # -----------------------
        submit_btn = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[contains(.,'Send My Dream Safari Request')]")
            )
        )

        wait.until(lambda d: submit_btn.is_enabled())

        # Submit
        submit_btn.click()

        print(f"✅ Submitted: {email}")

        # Wait after submission
        time.sleep(5)

    except Exception as e:
        print(f"❌ Error on iteration {index}:", e)


# -----------------------
# MAIN LOOP
# -----------------------
TOTAL_RUNS = 1000000   # ⚠️ keep small for testing

for i in range(TOTAL_RUNS):
    submit_quote(i)

    # Random delay (important)
    # delay = random.randint(5, 12)
    print(f"⏳ Waiting 3s...")
    time.sleep(3)

# -----------------------
# CLEANUP
# -----------------------
driver.quit()
print("✅ Finished all submissions")