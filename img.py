import requests
import os
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import cssutils

url = input("Website URL: ")
os.makedirs("images", exist_ok=True)

# --- Get HTML ---
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")

image_urls = set()

# --- IMG tags ---
for img in soup.find_all("img"):
    src = img.get("src")
    if src:
        image_urls.add(urljoin(url, src))

# --- CSS files ---
css_links = []
for link in soup.find_all("link", rel="stylesheet"):
    href = link.get("href")
    if href:
        css_links.append(urljoin(url, href))

# --- Parse CSS background images ---
for css_url in css_links:
    try:
        css_text = requests.get(css_url).text
        sheet = cssutils.parseString(css_text)

        for rule in sheet:
            if rule.type == rule.STYLE_RULE:
                bg = rule.style.getPropertyValue("background-image")
                if bg:
                    matches = re.findall(r'url\(["\']?(.*?)["\']?\)', bg)
                    for match in matches:
                        image_urls.add(urljoin(css_url, match))
    except:
        pass

# --- Download images ---
count = 1
for img_url in image_urls:
    try:
        img_data = requests.get(img_url).content
        ext = img_url.split(".")[-1][:4]
        with open(f"images/image_{count}.{ext}", "wb") as f:
            f.write(img_data)
        print("Downloaded:", img_url)
        count += 1
    except:
        print("Failed:", img_url)

print("Done 🔥")
