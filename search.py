from re import sub
from urllib.parse import quote, unquote
from html.parser import HTMLParser
from json import loads

from fetch import fetch
from pageviews import pageviews
# here we will search for a term using wikipedia's search api

class CategorySearchResultParser(HTMLParser):
    def __init__(self):
        self.in_result = False
        self.in_link = False
        self.result_data = ''
        self.category_url = ''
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
            self.category_url = next(
                value for (name, value) in attrs
                if name == 'href'
            )

    def handle_data(self, data):
        if self.in_result and self.in_link:
            result = sub(r'^Category:', '', data)
            self.result_data += result

    def handle_endtag(self, tag):
        if self.in_result and self.in_link and tag == 'a':
            print(self.result_data)
            # print(f'    ({self.category_url})')
            pageviews_json = pageviews(sub(r'^/wiki/', '', self.category_url))
            # print(pageviews_json)
            # print(type(pageviews_json))
            pageviews_dict = loads(pageviews_json)
            view_count = sum(item['views'] for item in pageviews_dict['items'])
            # print(pageviews_views)
            print(f'    View Count: {view_count}')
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






