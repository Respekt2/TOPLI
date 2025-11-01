import requests
from bs4 import BeautifulSoup
import re

def remove_html(text):
        if not text:
            return ""
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'[ \t\n\r\f\v\u00A0]+', ' ', text)
        text = text.strip()
        return text

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

def infoRealEstate():
    dist_real_estate = []
    urls = ["https://yapigundem.com/feed/",
            # "https://emlakkulisi.com/rss",
            # "https://www.dunya.com/rss",
            # "https://www.sozcu.com.tr/feeds-rss-category-emlak",
            # "https://www.emlaknews.com.tr/feed/",
            # "https://www.emlaknews.com.tr/haberler/category/konut-projeleri/istanbul-konut-projeleri/feed/",
            # "https://www.emlakmetrekare.com/guncel-kampanyalar/feed",
            # "https://www.emlakmetrekare.com/guncel-projeler/feed",
            # "https://www.gayrimenkulhaber.com/feed/",
            # "https://www.yeniakit.com.tr/rss/haber/emlak",
            # "https://www.emlakhaberi.com/rss/son-eklenenler.xml",
            # "https://www.emlakhaberi.com/rss/emlak-haberleri.xml",
            # "https://www.emlakhaberi.com/rss/ekonomi-haberleri.xml",
            # "https://www.emlakhaberi.com/rss/sektorel-haberler.xml",
            # "https://www.emlakhaberi.com/rss/konut-projeleri.xml",
            # "https://www.emlakhaberi.com/rss/emlak-rehberi.xml",
            # "https://www.emlakhaberi.com/rss/toki-haberleri.xml"
    ]
    for url in urls:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'xml')

        items = soup.find_all('item')
        for item in items:
            title = item.find('title').text if item.find('title') else 'Нет заголовка'
            description = item.find('description').text if item.find('description') else 'Нет описания'
            time = item.find("pubDate").text if item.find('pubDate') else 'Нет заголовка'
            content = item.find('content:encoded')
            if not content:
                content = item.find('content')
            content_text = content.text if content else 'Нет контента'

            clean_description = remove_html(description)
            clean_content = remove_html(content_text)
            dist_real_estate.append({
                'title': title,
                'description': clean_description,
                'content': clean_content,
                'time': time,
            })
    return dist_real_estate

if __name__ == '__main__':
    infoRealEstate()