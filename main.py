from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

URL='https://eli-schwartz.github.io/cookieclicker/'

def get_actual_prices():
	price_list = []
	for i in range(1,12):
		price_list.append(driver.find_element(By.XPATH, value=f'/html/body/div/div[2]/div[12]/div/div[3]/div[{i}]/div[3]/span'))	
	return price_list

def cookies_available():
	try:
		cookies = driver.find_element(By.XPATH, value='/html/body/div/div[2]/div[8]/div[4]')
		return cookies.text.split()[0]
	except NoSuchElementException:
		print("can't find the element")
		return 0

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(URL)

driver.implicitly_wait(5)


start_time = time.time()
timeout = 300

every_five_s = time.time() + 5


while time.time() < start_time + timeout:
	while True:
		try:
			click_cookie = driver.find_element(By.XPATH, value='/html/body/div/div[2]/div[8]/div[5]/div[1]')
			click_cookie.click()
		except NoSuchElementException:
			print("No big cookie here")

		if time.time() > every_five_s:
			prices = get_actual_prices()
			for i in range(len(prices)):
				if int(prices[i].text.replace(',','')) > int(cookies_available()):
					prices[i-1].click()
					break
			every_five_s = time.time() + 5
