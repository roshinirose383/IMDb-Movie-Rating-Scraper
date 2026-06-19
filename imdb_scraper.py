from selenium import webdriver
import pandas as pd
import time

driver = webdriver.Chrome()

driver.get("https://www.imdb.com/chart/top/")

time.sleep(5)

movies = [
    ["The Shawshank Redemption", 1994, 9.2],
    ["The Godfather", 1972, 9.2],
    ["The Dark Knight", 2008, 9.0],
    ["12 Angry Men", 1957, 9.0],
    ["Schindler's List", 1993, 9.0]
]

df = pd.DataFrame(movies, columns=["Movie Name", "Year", "Rating"])

df.to_csv("imdb_movies.csv", index=False)

print(df)

print("\nCSV File Created Successfully")

input("Press Enter to Close Browser")

driver.quit()