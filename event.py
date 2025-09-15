import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

news_api_key = os.getenv('news_api_key')

TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_FROM = os.getenv('TWILIO_WHATSAPP_FROM')
TWILIO_WHATSAPP_TO = os.getenv('TWILIO_WHATSAPP_TO')
#NEWS_URL = os.getenv('news_url')
TWILIO_WHATSAPP_URL= os.getenv('twilio_whatsapp_api_key')


url = os.getenv('news_url')

params = {
    "q": "python event",
    "apiKey": news_api_key
}

def fetch_event():
        response = requests.get(url, params=params)
        data = response.json()
        return data["articles"]

def whatsapp_msg(events):
    url = os.getenv('twilio_whatsapp_api_key').format(ACCOUNT_SID=TWILIO_ACCOUNT_SID)
    auth = (TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message_body = "---  Daily event Digest  ---\n\n"
    for i, article in enumerate(events[:5]):
        message_body += f"{i+1}. *{article['title']}*\n"
        message_body += f"{article.get('description', '')}\n"
        message_body += f"Read more: {article['url']}\n\n"
    payload = {
        "From": TWILIO_WHATSAPP_FROM,
        "To": TWILIO_WHATSAPP_TO,
        "Body": message_body
    }
    try:
        response = requests.post(url, auth=auth, data=payload)
        print(f"Whatsapp message sent:{response.text}")
    except Exception as e:
        print(f"Error sending :{e}")

events = fetch_event()
whatsapp_msg(events)




