import re

URL_REGEX = r'hxxps?://[^\s<>"]+|https?://[^\s<>"]+|www\.[^\s<>"]+'

def refang_url(url):
    url = url.replace("[.]", ".")
    url = url.replace("hxxp://", "http://")
    url = url.replace("hxxps://", "https://")
    return url

def extract_urls(text):
    raw_urls = re.findall(URL_REGEX, text)
    cleaned_urls = []

    for url in raw_urls:
        cleaned_urls.append(refang_url(url))

    return list(set(cleaned_urls))
