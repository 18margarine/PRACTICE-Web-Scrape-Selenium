from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import os
from time import sleep

URL = 'https://www.globalsqa.com/git-cheat-sheet/'
CHROMEDRIVER_PATH = os.path.dirname(os.path.abspath(__file__)) + r"\chromedriver\chromedriver.exe"

ad_bool = None

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

service = Service(executable_path=CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.get(URL)
driver.maximize_window()

action = ActionChains(driver)
wait = WebDriverWait(driver, 10)

buttons = wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, 'a[class="wp-block-file__button"]')))
for button in buttons:
    driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", button)
    print("found one")
    print(button.text)
    # sleep(1)
    button.click()

    iframe_active = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[id="aswift_"]')))
    if iframe_active.is_displayed():
        print("active")
    else:
        print("no active")


    js_script = """
                const elements = document.getElementsByClassName('adsbygoogle adsbygoogle-noablate');
                while (elements.length > 0) {
                elements[0].remove();
                }
            """
    driver.execute_script(js_script)
    js_script_iframes = """
                var iframes = document.querySelectorAll('iframe[id^="aswift_"], iframe[id^="ad_iframe"]');
                for (var i = 0; i < iframes.length; i++) {
                iframes[i].hidden = true; // or remove()
                }
            """
    driver.execute_script(js_script_iframes)
    # try:
    #     iframe = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[id="aswift_2"]')))
    #     driver.switch_to.frame(iframe)
    #     close_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'div[id="dismiss-button"]')))
    #     close_btn.click()
    #     driver.switch_to.default_content()
    #     print("Close ad")
    # except TimeoutException:
    #     driver.switch_to.default_content()
    #     print("No ad")

