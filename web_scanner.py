import requests
from bs4 import BeautifulSoup

def scan_website(url):

    response = requests.get(url)

    print("\nStatus Code:", response.status_code)

    print("\nHeaders:\n")
    print(response.headers)

    soup = BeautifulSoup(response.text, "html.parser")

    forms = soup.find_all("form")

    print(f"\nForms Found: {len(forms)}")

    for form in forms:
        print(form)