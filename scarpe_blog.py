import requests
import time
import os
from dotenv import load_dotenv
load_dotenv()

url = os.getenv('techrunch_url')

TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_FROM = os.getenv('TWILIO_WHATSAPP_FROM')
TWILIO_WHATSAPP_TO = os.getenv('TWILIO_WHATSAPP_TO')
TWILIO_WHATSAPP_URL = os.getenv('twilio_whatsapp_api_key')

def fetch_articles():
    response = requests.get(url)
    data = response.json()
    metadata = []
    for article in data:
        metadata.append({
            'title': article['title']['rendered'].replace('<p>', '').replace('</p>', ''),
            'url': article['link'],
            'author': article['author'],
            'summary': article['excerpt']['rendered'].replace('<p>', '').replace('</p>', '')
        })
    return metadata

def send_whatsapp(metadata):
    url = os.getenv('twilio_whatsapp_api_key').format(ACCOUNT_SID=TWILIO_ACCOUNT_SID)
    auth = (TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message_body = "---  Daily Blog Digest  ---\n\n"
    for i, article in enumerate(metadata[:5]):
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
metadata = fetch_articles()
send_whatsapp(metadata)