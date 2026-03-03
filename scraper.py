import sys
import requests
from bs4 import BeautifulSoup

if len(sys.argv) < 2:
    print("No URL, Provide a valid link!!\n")
    sys.exit()
else:
    url_present = sys.argv[1]

if not url_present.startswith("http"):
    url_present = "https://" + url_present

is_response = requests.get(url_present)
if is_response.status_code != 200:
    print("Not Found!!, Not able to retrieve website.")
    sys.exit()
else:
    print("Got Request!!!, Able to found website.\n")
found_content = is_response.text


new_beauty_soup = BeautifulSoup(found_content, "html.parser")
if new_beauty_soup.title:
    print(new_beauty_soup.title.get_text())
else:
    print("Not Title Found!!!!")
print()


if new_beauty_soup.body:
    body_text = new_beauty_soup.body.get_text(separator="\n", strip=True)
    print(body_text)
else:
    print("Not body content found!!")
print()


links = new_beauty_soup.find_all("a")
for link in links:
    href_link = link.get("href")
    if href_link:
        print(href_link)
