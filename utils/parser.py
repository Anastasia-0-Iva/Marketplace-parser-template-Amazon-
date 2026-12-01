from bs4 import BeautifulSoup
import re

product_price = []
product_rating = []
product_mb = []
product_pages = []
all_result = []

def parser_amazon(soup):
    #Цена
    price_elements = soup.find_all(class_='tr-popup__arrow')
    for price in price_elements:
        price_txt = price.get_text(strip=True)
        clean_price = re.search(r'\d+', price_txt)
        if clean_price:
            result_price = clean_price.group()
            product_price.append(result_price)

    #Оценка
    rating_elements = soup.find_all(class_='tr-popup__arrow')
    for rating in rating_elements:
        rating_txt = rating.get_text(strip=True)
        clean_rating = re.search(r'\d+', rating_txt)
        if clean_rating:
            result_rating = clean_rating.group()
            product_rating.append(result_rating)

    #Вес файла
    mb_elements = soup.find_all(class_='tr-popup__arrow')
    for mb in mb_elements:
        mb_text = mb.get_text(strip=True)
        clean_mb = re.search(r'\d+', mb_text)
        if clean_mb:
            result_mb = clean_mb.group()
            product_mb.append(result_mb)

    #Кол-во страниц
    pages_elements = soup.find_all(class_='tr-popup__arrow')
    for pages in pages_elements:
        pages_text = pages.get_text(strip=True)
        clean_pages = re.search(r'\d+', pages_text)
        if clean_pages:
            result_pages = clean_pages.group()
            product_pages.append(result_pages)

    for price, rating, mb, pages in zip(product_price, product_rating, product_mb, product_pages):
        items = {'price': price,
                 'rating': rating,
                 'mb':mb,
                 'pages':pages}
        all_result.append(items)
    return all_result


