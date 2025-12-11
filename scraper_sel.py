from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import os

DOWNLOAD_PATH = os.path.dirname(os.path.abspath(__file__)) + r"\Downloads"

class SeleniumBot:
    def __init__(self, chromedriver, timeout = 10):
        self.chromedriver = chromedriver
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option('detach', True)
        chrome_options.add_experimental_option("excludeSwitches", ["disable-popup-blocking"])
        chrome_options.add_experimental_option("prefs",{"plugins.always_open_pdf_externally": True,
                                                        "download.default_directory":DOWNLOAD_PATH,
                                                        "download.prompt_for_download": False,
                                                        "download.directory_upgrade": True})
        service = Service(executable_path=self.chromedriver)

        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.actions = ActionChains(self.driver)
        self.wait = WebDriverWait(self.driver, timeout)
        self.by_map = {
            'css': By.CSS_SELECTOR,
            'id': By.ID,
            'name': By.NAME,
            'xpath': By.XPATH,
            'tag': By.TAG_NAME,
            'link':By.LINK_TEXT,
            'class': By.CLASS_NAME
        }

    def go(self, url):
        self.driver.get(url)
        self.driver.maximize_window()

    def hover(self, by, value):
        by = self.by_map[by.lower()]
        point =  self.wait.until(EC.presence_of_element_located((by, value)))
        self.actions.move_to_element(point).perform()

    def click(self, by, value):
        by = self.by_map[by.lower()]
        click = self.wait.until(EC.presence_of_element_located((by, value)))
        click.click()

    def switch_to_iframe(self, by, value, tag='iframe'):
        by = self.by_map[by.lower()]
        container = self.driver.find_element(by, value)
        iframe = container.find_element(By.TAG_NAME, tag)
        self.driver.switch_to.frame(iframe)

    def find_all(self, by, value):
        try:
            by = self.by_map[by.lower()]
            return self.wait.until(EC.visibility_of_all_elements_located((by, value)))
        except TimeoutException:
            return None

    def find(self, by, value):
        by = self.by_map[by.lower()]
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def button_find(self, by, value):
        by = self.by_map[by.lower()]
        return self.wait.until(EC.element_to_be_clickable((by, value)))

    def switch_to_alert(self):
        return self.driver.switch_to.alert

    def switch_to_tab(self):
        tab = self.driver.window_handles
        self.driver.switch_to.window(tab[1])
        print("switched to tab")

    def close_tab(self):
        tab = self.driver.window_handles
        self.driver.close()
        self.driver.switch_to.window(tab[0])
        print("back to main")

    def close_ad(self, by, value):
        by = self.by_map[by.lower()]
        try:
            iframe = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'iframe[id^="aswift_"]')))
            self.driver.switch_to.frame(iframe)
            close_btn = self.wait.until(EC.presence_of_element_located((by, value)))
            close_btn.click()
            self.driver.switch_to.default_content()
            print("Ad closed")
        except TimeoutException:
            self.driver.switch_to.default_content()
            print("No ad detected")

    def download(self):
        try:
            buttons = self.wait.until(EC.visibility_of_all_elements_located
                                   ((By.CSS_SELECTOR, 'a[class="wp-block-file__button"]')))
            for button in buttons:
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});",
                                           button)
                button.click()
                print("Found one")
            print("Downloaded")
        except TimeoutException:
            print("No Download button")

    def remove_google_vignette(self):
        js_script = """
            const elements = document.getElementsByClassName('adsbygoogle adsbygoogle-noablate');
            const countAds = elements.length;
            while (elements.length > 0) {
            elements[0].remove();
            }
            return countAds;
        """
        removed_ads = self.driver.execute_script(js_script)
        js_script_iframes = """
            const iframes = document.querySelectorAll('iframe[id^="aswift_"], iframe[id^="ad_iframe"]');
            const countFrames = iframes.length;
            for (let i = 0; i < iframes.length; i++) {
            iframes[i].hidden = true;
            }
            return countFrames;
        """
        removed_iframes = self.driver.execute_script(js_script_iframes)
        print("Removing ads")
        print(f"ads: {removed_ads}")
        print(f"iframes: {removed_iframes}")


