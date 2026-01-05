import requests
from bs4 import BeautifulSoup as bf
from utils.logger import logging as log

class scrapper:
    def __init__(self):
        pass

    def scrapper(self,url):
        try:
            log.info(f"Scrapping {url}")

            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) "
                              "Chrome/120.0.0.0 Safari/537.36",
                "Accept-Language": "en-US,en;q=0.9"
            }

            r = requests.get(url, headers=headers)
            log.info(f"server status code: {r.status_code}")
            log.info(f"server status code: {r.text[:500]}")
            soup = bf(r.content)
            content = soup.prettify()
            log.info(content)
            return content
        except Exception as e:
            log.info(e)
