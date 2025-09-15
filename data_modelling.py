
import json
from insert_json import insert_data
from models.scraped_data import ScrapedData

def main():
    with open(r"C:\Users\ASUS\OneDrive\Desktop\python_project\web_scarper\schemas.json") as file:
        data = json.load(file)
    scraped_data = ScrapedData(**data)
    insert_data(scraped_data)

if __name__ == "__main__":
    main()