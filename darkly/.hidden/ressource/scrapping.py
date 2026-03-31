import requests
from bs4 import BeautifulSoup as bs

def getREADME(url):
    page = requests.get(url)
    soup = bs(page.content, "html.parser")
    results = soup.find_all("a")
    for href in results[1:]:
        tempurl = url + href.get("href")
        if href.get("href") == "README":
            response = requests.get(tempurl)
            if "flag" in response.text:
                print(response.text)
                exit(0)
        else:
            getREADME(tempurl)
            print(tempurl)

url = 'http://localhost:8080/.hidden/'
getREADME(url)