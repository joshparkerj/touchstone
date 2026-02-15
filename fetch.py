from re import sub
from http.client import HTTPSConnection
# this function will help get a page from the internet

def fetch(url):
    # if the url starts with https we have to remove that part
    url = sub(r'^https://', '', url)
    domain, path = url.split('/', 1)
    # print(domain) # print for debugging if needed 
    path = '/' + path
    # print(path) # print for debugging if needed 
    conn = HTTPSConnection(domain)
    req = conn.request(
        "GET",
        path,
        "",
        {"User-Agent": "Python 3.14.2"}
    )

    res = conn.getresponse()

    page_bytes = res.read()

    # convert bytes to string before returning
    page = page_bytes.decode()
    # print(page) # maybe print page for debugging (but it is a lot of html)
    return page

