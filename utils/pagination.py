from itertools import product
from fake_useragent import UserAgent
import time
from bs4 import BeautifulSoup
import pandas as pd
import openpyxl
from curl_cffi import requests
import sqlite3
from parser import parser_amazon

def data():
    product = input('Введите название товара: ')
    url = f'https://www.amazon.com/s?k={product}&crid=56ZD76R7ASMW&sprefix=sql%2Caps%2C280&ref=nb_sb_noss_1'
    ua = UserAgent()

    headers = {'User-Agent': ua.random}

    all_data = []
    for page in range(1, 100):
        try:
            responce = requests.get(f'{url}&page={page}', headers=headers, impersonate='firefox135')
            responce.raise_for_status()
            soup = BeautifulSoup(responce.text, 'html.parser')
            res = parser_amazon(soup)
            if res:
                all_data.extend(res)
                print(f'Страница: {page}, товаров: {len(res)}')
                time.sleep(30)

        except requests.exceptions.RequestException as e:
            if responce.status_code == 404:
                print('Страницы закончились')
                break
            elif responce.status_code == 503:
                print('Блок от Амазона')
                time.sleep(60)
            else:
                print(f'Ошибка! {e}')
                time.sleep(25)

    return all_data

#-----------------3 ТИПА ВЫГРУЗКИ ДАННЫХ НА ВЫБОР------------------

# Excel

if __name__ == '__main__':
    products = data()
    df = pd.DataFrame(products)
    df.to_excel('Amazon.xlsx', index=False)
    print(f'Собрано: {len(products)} карточек товаров.')

# CSV

#if __name__ == '__main__':
#    products = data()
#    df = pd.DataFrame(products)
#    df.to_csv('Amazon.csv', index=False)
#    print(f'Собрано: {len(products)} карточек товаров.')

# SQL

#if __name__ == '__main__':
#    products = data()
#    df = pd.DataFrame(products)
#    conn = sqlite3.connect('Amazon.db')
#    df.to_sql('amazon_products', conn, if_exists='replace', index=False)
#    conn.close()
#    print(f'Собрано: {len(products)} карточек товаров.')
