from fastapi import FastAPI
import requests
app=FastAPI()
@app.get("/")
def scantheinternet():
    website_list=["https://www.google.com", "https://github.com", "https://fake-site-123.com"]
    report=[]
    for site in website_list:
        try:
            response=requests.get(site)
            if response.status_code==200:
                status="UP"
            else:
                status="struggling"
        except:
            status="failed"
        report.append({"site":site,"status":status})
    return report
