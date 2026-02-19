import requests
from bs4 import BeautifulSoup
import fake_useragent  # type: ignore

user = fake_useragent.UserAgent().random

header = {'user-agent': user}

link = 'https://browser-info.ru'
responce = requests.get(link, headers = header).text
soup = BeautifulSoup(responce, 'lxml')
block = soup.find('div', id = 'tool_padding')

js_block = block.find('div', id = 'javascript_check')
js_code = js_block.find_all('span')[1].text
print(f'JavaScript: {js_code}')

flash_block = block.find('div', id = 'flash_version')
flash_code = flash_block.find_all('span')[1].text
print(f'Flash: {flash_code}')

cookie_block = block.find('div', id = 'cookie_check')
cookie_code = cookie_block.find_all('span')[1].text
print(f'Cookie: {cookie_code}')

print(f'User-agent: {user}')