from bs4 import BeautifulSoup
import requests
import pandas as pd
import lxml

# r = requests.get(url)
# # print(r)
# soup = bs(r.text , "lxml")
# # print(soup)
# nextpage = soup.find("a" , class_ = "_9QVEpD").get("href")
# url = f"https://www.flipkart.com{nextpage}"
# print(url)

product_name = []
prices = []
description = []
reviews = []

url = f"https://www.flipkart.com/search?q=mobiles+under+15000+5g&sid=tyy%2C4io&as=on&as-show=on&otracker=AS_QueryStore_OrganicAutoSuggest_1_13_na_na_na&otracker1=AS_QueryStore_OrganicAutoSuggest_1_13_na_na_na&as-pos=1&as-type=RECENT&suggestionId=mobiles+under+15000+5g%7CMobiles&requestId=9e86c0ae-7603-4a63-ba60-13c5c4a7ed12&as-backfill=on&page=1"

r = requests.get(url)
sample = BeautifulSoup(r.text ,"lxml")
# print(ur)

names = sample.find_all("div" , class_ = "KzDlHZ")
price = sample.find_all("div" , class_ = "Nx9bqj _4b5DiR")

for i in names:
    name = i.text 
    product_name.append(name)

for i in price:
    prices.append(i.text)

