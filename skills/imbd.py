from bs4 import BeautifulSoup

from utils.scaper import scrapper
class IMDB:
    def __init__(self):
        pass
    def imdbInitiate(self,url):
        scraper = scrapper()
        htmlScrap = scraper.scrapper(url)
        return htmlScrap