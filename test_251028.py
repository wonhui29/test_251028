import requests
import pandas as pd
from bs4 import BeautifulSoup

url = 'https://finance.naver.com/sise/sise_market_sum.nhn?sosok=0&page=1'
headers = {'User-Agent': 'Mozilla/5.0'}

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, 'lxml')

table = soup.select_one('table.type_2')
df = pd.read_html(str(table), header=0)[0]

df = df.dropna(how='all').head(50)

df = df.replace(',', '', regex=True)

df.to_csv('KOSPI_TOP50.csv', encoding='cp949', index=False, sep=';')


print("=== 저장 완료 ===")
print("파일명: KOSPI_TOP50.csv")
print(df.head())
