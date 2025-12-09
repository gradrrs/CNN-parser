from bs4 import BeautifulSoup
import requests

url = 'https://edition.cnn.com/business/tech'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

page = requests.get(url, headers=headers)
print(f"{page.status_code}")

if page.status_code == 200:
    soup = BeautifulSoup(page.text, "html.parser")
    filteredNews = []
    
    #print(soup)

    news_selectors = [
        ('span', 'container__headline-text'), #посмотрел через код элемента
    ]
    
    for tag_name, class_name in news_selectors:
        elements = soup.find_all(tag_name, class_=class_name)
        print(f"Найдено элементов с {tag_name}.{class_name}: {len(elements)}")
        
        for elem in elements:
            text = elem.get_text(strip=True)
            if text and len(text) > 10: 
                filteredNews.append(text)
        
        if len(filteredNews) >= 5:
            break
    
    filteredNews = list(set(filteredNews))
    
    print(f"\n Всего {len(filteredNews)}\n новостей")
    
    if filteredNews:
        for i, data in enumerate(filteredNews[:10], 1):
            print(f"{i}. {data}")
    else:
        print("Новости не найдены")
        
else:
    print("Не удалось загрузить страницу")

if filteredNews:
    with open('cnn_news.txt', 'w', encoding='utf-8') as f:
        f.write(f"CNN Tech News ({len(filteredNews)}):\n\n")
        for i, news in enumerate(filteredNews[:10], 1):
            f.write(f"{i}. {news}\n")
    print(f"\n Новости сохранены в cnn_news.txt")