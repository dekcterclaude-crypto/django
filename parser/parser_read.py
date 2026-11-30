import requests
from bs4 import BeautifulSoup as Bs

URL = "https://adam.kg/ru/"

HEADERS = {
    'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
    }

def get_html(url, params=''):
    request = requests.get(url, headers=HEADERS, params=params)
    return request

def get_data(html):
    bs = Bs(html, features='html.parser')
    items = bs.find_all('a', href=True)

    read_list = []

    for item in items:
        image_tag = item.find('img')

        if image_tag:
            title = image_tag.get('alt', '').strip()
            image = URL + image_tag.get('src', '')
            url = URL + item.get('href', '')

            if title and image and url:
                read_list.append({
                    'title': title,
                    'author': 'Не указан',
                    'genre': 'Не указан',
                    'image': image,
                    'url': url
                })

    return read_list

def parsing_read():
    response = get_html(URL)

    if response.status_code == 200:
        read_list2 = []
        read_list2.extend(get_data(response.text))
        return read_list2
    else:
        raise Exception('Ошибка парсинга')
