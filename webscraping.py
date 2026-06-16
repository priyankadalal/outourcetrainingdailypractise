import requests
from bs4 import BeautifulSoup
url = "https://www.playstation.com/en-in/"

response =requests.get(url)
#print(response.text)
soup= BeautifulSoup(response.text,"html.parser")

title= soup.title.text
print(f'Title: {title}')

h1=soup.find("h1")
print({h1.text})

p=soup.find("p")
print({p.text})

links= soup.find_all("a")

for link in links:
    print(link.text)
    print(link.get("href"))


