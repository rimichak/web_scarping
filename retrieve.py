import json
from insert_json import get_data
import os
import requests
import time
from dotenv import load_dotenv
from models.scraped_data import ScrapedData

load_dotenv()
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_FROM = os.getenv('TWILIO_WHATSAPP_FROM')
TWILIO_WHATSAPP_TO = os.getenv('TWILIO_WHATSAPP_TO')
TWILIO_WHATSAPP_URL = os.getenv('twilio_whatsapp_api_key').format(ACCOUNT_SID=TWILIO_ACCOUNT_SID)

data = get_data({})
scraped_data_list = []
for doc in data:
    scraped_data = ScrapedData(**doc)
    print(scraped_data)
    scraped_data_list.append(scraped_data)

def send_whatsapp_message(body, url, auth, from_number, to_number, chunk_size=1600):
    total_parts = (len(body) // chunk_size) + 1
    for i in range(0, len(body), chunk_size):
        chunk = body[i:i + chunk_size]
        part_num = (i // chunk_size) + 1
        if total_parts > 1:
            chunk = f"(Part {part_num}/{total_parts})\n{chunk}"

        payload = {
            "From": TWILIO_WHATSAPP_FROM,
            "To": TWILIO_WHATSAPP_TO,
            "Body": chunk
        }
        response = requests.post(url, auth=auth, data=payload)
        print(f"WhatsApp message sent (Part {part_num}/{total_parts}): {response.status_code} {response.text}")

        # ** Add a 3-second delay between each message to respect sandbox limits **
        time.sleep(3)

for scraped_data in scraped_data_list:
    message_body = f"*Date:* {scraped_data.date}\n\n"

    if scraped_data.scraped:
        message_body += "*Scraped Items:*\n"
        for scraped_item in scraped_data.scraped:
            message_body += f"• {scraped_item.title}: {scraped_item.url}\n"

    if scraped_data.job:
        message_body += "\n*Job:*\n"
        for job in scraped_data.job:
            message_body += f"• {job.title}: {job.url}\n"

    if scraped_data.internship:
        message_body += "\n*Internship:*\n"
        for internship in scraped_data.internship:
            message_body += f"• {internship.title}: {internship.url}\n"

    if scraped_data.events:
        message_body += "\n*Events:*\n"
        for event in scraped_data.events:
            message_body += f"• {event.title}: {event.url}\n"

    send_whatsapp_message(
        body=message_body,
        url=TWILIO_WHATSAPP_URL,
        auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN),
        from_number=TWILIO_WHATSAPP_FROM,
        to_number=TWILIO_WHATSAPP_TO,
        chunk_size=1600
    )
