from re import sub
from urllib.parse import quote, unquote
from html.parser import HTMLParser

from fetch import fetch
# here we will search for a term using wikipedia's search api

class CategorySearchResultParser(HTMLParser):
    def __init__(self):
        self.in_result = False
        self.in_link = False
        self.result_data = ''
        super().__init__()

    def handle_starttag(self, tag, attrs):
        if (
            not self.in_result and
            tag == 'li' and
            'class' in [name for (name, _) in attrs] and 
            'mw-search-result-ns-14' in next(
                value for (name, value) in attrs 
                if name == 'class'
            )
        ):
            self.in_result = True
            return

        if (
            self.in_result and
            not self.in_link and
            tag == 'a' and
            'title' in [name for (name, _) in attrs]
        ):
            self.in_link = True
            return

    def handle_data(self, data):
        if self.in_result and self.in_link:
            result = sub(r'^Category:', '', data)
            self.result_data += result

    def handle_endtag(self, tag):
        if self.in_result and self.in_link and tag == 'a':
            print(self.result_data)
            self.in_result = False
            self.in_link = False
            self.result_data = ''



def search(term):
    print('Searching! 🔍')
    unspaced = sub(r'\s+', r'+', term)
    search_intitle = f'intitle:"{unspaced}"'
    quoted = quote(search_intitle, safe='/+')
    url = ('https://en.wikipedia.org/' +
        'w/index.php?search=' +
        quoted +
        '&ns14=1') # 14 is the wikipedia search namespace for categories
    # print(url) # print for debugging if needed
    search_page = fetch(url)
    parser = CategorySearchResultParser()
    parser.feed(search_page)

    # [...x.querySelectorAll('li.mw-search-result-ns-14 a[title]')]
    # .map(e => e.title.replace(/^Category:/g, ''))
    return 'done', False, None, None






