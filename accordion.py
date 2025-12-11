from time import sleep
from scraper_sel import SeleniumBot
import os

URL = "https://www.globalsqa.com/"
CHROMEDRIVER_PATH = os.path.dirname(os.path.abspath(__file__)) + r"\chromedriver\chromedriver.exe"
RETRIES = 3
i = 0

bot = SeleniumBot(CHROMEDRIVER_PATH)
bot.go(URL)

bot.hover('id', "menu-item-2822")
bot.hover('id', "menu-item-2823")
bot.click('id', "menu-item-2835")
bot.switch_to_iframe('css', '[aria-labelledby="tab_item-0"]')
headers = bot.find_all('css', ".ui-accordion-header")

if not headers:
    print("Page not fully loaded")
else:
    for header in headers:
        header_id = header.get_attribute('id')
        sleep(1)
        header.click()
        content = bot.find('css', f'div[aria-labelledby="{header_id}"] p')

        print(header.text)
        print(content.text)
        print('\n')