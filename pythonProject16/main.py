from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import csv

driver_path = r"C:\Users\IT\Downloads\edgedriver_win64\msedgedriver.exe"

options = webdriver.EdgeOptions()
options.add_argument("--start-maximized")

service = Service(driver_path)
driver = webdriver.Edge(service=service, options=options)

url = "https://www.boxofficemojo.com/chart/top_lifetime_gross/?area=XWW"
driver.get(url)

wait = WebDriverWait(driver, 20)
wait.until(lambda d: len(d.find_elements(By.XPATH, '//table//tr')) > 10)

rows = driver.find_elements(By.XPATH, '//table//tr')

movies_data = []

for row in rows[1:]:
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) > 1:
        rank = cols[0].text.strip()
        title = cols[1].text.strip()
        lifetime_gross = cols[3].text.strip() if len(cols) > 3 else ""
        release_date = cols[-1].text.strip()
        movies_data.append([rank, title, lifetime_gross, release_date])

with open("top_200_movies.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Rank", "Title", "Lifetime Gross", "Release Date"])
    writer.writerows(movies_data)

print("top_200_movies.csv saved succesfully")

driver.quit()
