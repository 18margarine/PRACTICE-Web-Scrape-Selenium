from time import sleep
from scraper_sel import SeleniumBot
import os

URL = "https://www.globalsqa.com/"
CHROMEDRIVER_PATH = os.path.dirname(os.path.abspath(__file__)) + r"\chromedriver\chromedriver.exe"

bot = SeleniumBot(CHROMEDRIVER_PATH)
bot.go(url=URL)

bot.hover('id', 'menu-item-2822')
bot.hover('id', 'menu-item-2824')
bot.click('id', 'menu-item-2838')

name_field = bot.find('css','[name="name"]')
name_field.click()
name_field.send_keys('allen')
email_field = bot.find('css','[name="email"]')
email_field.click()
email_field.send_keys('allen_email.com')
interest_button = bot.find('css','a[ui-sref="form.interests"]')
interest_button.click()
sleep(1)
radio_button = bot.button_find('css','input[value="ps"]')
radio_button.click()
payment_button = bot.find('css','a[ui-sref="form.payment"]')
payment_button.click()
submit_button = bot.find('css','button[type="submit"]')
submit_button.click()
alert = bot.switch_to_alert()
alert.accept()


