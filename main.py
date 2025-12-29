import requests
def scanning_internet():
    website_list=["https://www.google.com", "https://www.github.com"]
    for site in website_list:
        response=requests.get(site)
        print(site)
        print(response.status_code)
scanning_internet()