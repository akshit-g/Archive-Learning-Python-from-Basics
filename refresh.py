from selenium import webdriver

browser= webdriver.Edge()

browser.get('https://learn.upes.ac.in')

#Refreshes the web page
for i in range (2000):
    browser.refresh()