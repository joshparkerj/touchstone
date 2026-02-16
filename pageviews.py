from datetime import datetime, timedelta

from fetch import fetch

# this function will get the page views through the rest api

def pageviews(page_name):
    today = datetime.now().strftime('%Y%m%d')
    startDate = (
        datetime.now() - timedelta(days=7)
    ).strftime('%Y%m%d')

    pageviews_url = (
        'https://wikimedia.org/api/rest_v1' +
        '/metrics/pageviews/per-article/' +
        'en.wikipedia/all-access/user/' +
        page_name +
        f'/daily/{startDate}/{today}'
    )

    pageviews_json = fetch(pageviews_url)
    return pageviews_json
