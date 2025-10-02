from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def googleSearch(searchItem, browser):
    browser.get('https://google.com/search?q='+searchItem)

def clickFirstLink(browser):
    time.sleep(2)
    first_link = browser.find_element(By.CSS_SELECTOR, "h3")
    first_link.click()

if __name__=="__main__": 
    searchItem = input('Enter Search Item: ')
    chromedriverPath = './chromedriver.exe'
    browser = webdriver.Chrome(chromedriverPath)
    browser.maximize_window()
    googleSearch(searchItem, browser)
    clickFirstLink(browser)
