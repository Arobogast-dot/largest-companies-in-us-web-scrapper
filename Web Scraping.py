#!/usr/bin/env python
# coding: utf-8

# In[1]:


# import libraries

from bs4 import BeautifulSoup
import requests
import smtplib
import time
import datetime 
import pandas as pd


# In[2]:


# coonect to web
url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue'

session = requests.Session()
session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
        " like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
    ),
    "Referer": "https://en.wikipedia.org",
})

# Visit homepage first to get session cookies
session.get("https://en.wikipedia.org")

#fetch the product page
page = session.get(url)

soup = BeautifulSoup(page.text, "html")

print(soup)


# In[3]:


table = soup.find('table', class_ = 'wikitable sortable')

print(table.prettify())


# In[4]:


world_titles = table.find_all('th')


# In[5]:


world_table_titles = [title.text for title in world_titles]

print(world_table_titles)


# In[6]:


df = pd.DataFrame(columns = world_table_titles)

df


# In[7]:


column_data = table.find_all('tr')

for row in column_data[1:]:
    row_data = row.find_all('td')
    individual_row_data = [data.text for data in row_data]

    length = len(df)
    df.loc[length] = individual_row_data


# In[8]:


df


# In[14]:


df.to_csv(r'C:\Users\Пользователь\Desktop\Python Web Scraping\Output Folder\Companies.csv', index = False, sep = ';', encoding = 'utf-8-sig')


# In[ ]:




