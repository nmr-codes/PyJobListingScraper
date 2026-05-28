import requests as rq
import pandas as pd
import csv
from bs4 import BeautifulSoup


def get_html_code(url: str):
    with open('index.html', 'w') as f:
        f.write(rq.get(url).text)

def info_extractor(soup: BeautifulSoup, class_name: str):
    items = soup.find_all(class_=class_name)
    output = []
    for item in items:
        output.append(item.string)
    return output

def get_jd_pages(soup: BeautifulSoup):
    card_footers = soup.find_all(class_='card-footer')
    urls = []
    for card_footer in card_footers:
        urls.append(card_footer.find('a').find_next_sibling('a')['href'])
    return urls

def main():
    url = "https://realpython.github.io/fake-jobs/"
    get_html_code(url=url)
    with open('index.html', 'r') as f:
        soup = BeautifulSoup(f, 'html.parser')
    job_titles = info_extractor(soup=soup, class_name='title is-5')
    company_names = info_extractor(soup=soup, class_name='company')
    jd_pages = get_jd_pages(soup=soup)
    locations = info_extractor(soup=soup, class_name='location')
    df = pd.DataFrame({
        'job_title': job_titles,
        'company_name': company_names,
        'jd_page': jd_pages,
        'location': locations
    })
    df.to_csv('data.csv', quoting=csv.QUOTE_NONNUMERIC, index=False)

if  __name__ == '__main__':
    main()