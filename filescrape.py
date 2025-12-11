from scraper_sel import SeleniumBot
from time import sleep
import os

URL = 'https://www.globalsqa.com/'
CHROMEDRIVER_PATH = os.path.dirname(os.path.abspath(__file__)) + r"\chromedriver\chromedriver.exe"

bot = SeleniumBot(CHROMEDRIVER_PATH,10)
bot.go(url=URL)

bot.click('id', 'menu-item-6898')
all_links = bot.find_all('css','a[rel="noreferrer noopener"]')

for link in all_links:
    sleep(1)
    print(link.text)
    link.click()
    bot.remove_google_vignette()
    sleep(1)
    bot.switch_to_tab()
    sleep(1)
    bot.download()
    bot.remove_google_vignette()
    bot.close_tab()

    # bot.close_ad('css', 'div[id="dismiss-button"]')

# git = all_links[0]
# vim = all_links[1]

# print(git.text)
# sleep(1)
# git.click()
# sleep(1)
# bot.switch_to_tab()
# bot.download()
# bot.close_ad('css', 'div[id="dismiss-button"]')
# bot.remove_google_vignette()
# sleep(2)
# bot.close_tab()
# sleep(1)
# vim.click()
# sleep(2)