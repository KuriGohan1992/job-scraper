from bs4 import BeautifulSoup
import requests
import csv

url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")
jobs = soup.find_all("div", class_="column is-half")

with open("jobs.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Job Title", "Company Name", "Location", "Date"])

    for job in jobs:
        title = job.find("h2", class_="title is-5").text
        company = job.find("h3", class_="subtitle is-6 company").text
        location = job.find("p", class_="location").text.strip()
        date = job.find("p", class_="is-small has-text-grey").time["datetime"]

        writer.writerow([title, company, location, date])



