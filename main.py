import json
import scarpe_blog
import job
import internship
import event
import datetime

def format_data(data):
    return [
        {
            "title": item.get("title"),
            "url": item.get("url"),
           "author": str(item.get("author")) if item.get("author") else "",
            "summary": item.get("description") or item.get("content")
        }
        for item in data
    ]

def create_json_schema(scarped_blog_data, job_data, internship_data, event_data):
     current_date = datetime.date.today().strftime("%y-%m-%d")
     schema = {
        "date": current_date,
        "scarped": scarped_blog_data,
        "job": format_data(job_data),
        "internship": format_data(internship_data),
        "events": format_data(event_data)
    }
     return schema

    

def main():
    metadata = scarpe_blog.fetch_articles()
    try:
        scarpe_blog.send_whatsapp(metadata)
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")

    jobs = job.fetch_job()[:5]
    try:
        job.whatsapp_msg(jobs)
    except Exception as e:
        print(f"Error sending messages: {e}")
    
    articles = internship.fetch_news()[:5]
    try:
        internship.whatsapp_msg(articles)
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")

    events = event.fetch_event()[:5]
    try:
        event.whatsapp_msg(events)
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")

    json_schema = create_json_schema(metadata, jobs, articles, events)
    with open('schemas.json', 'w') as f:
        json.dump(json_schema, f, indent = 4)



if __name__ =="__main__":
    main()
