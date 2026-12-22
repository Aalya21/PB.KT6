
import urllib.request
import xml.etree.ElementTree as ET
from html import escape

# Адрес RSS-ленты
url = "https://www.vedomosti.ru/rss/articles.xml"

# Скачиваем RSS-ленту
request = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        rss_data = response.read()

    # Разбираем XML
    root = ET.fromstring(rss_data)

    # Получаем список новостей
    items = root.findall(".//item")

    # Создаем HTML-страницу
    html_content = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Последние новости</title>
    </head>
    <body>
        <h1>Последние новости</h1>
        <dl>
    """

    # Добавляем пять последних новостей
    for item in items[:5]:
        title = item.findtext("title", default="Без заголовка")
        link = item.findtext("link", default="")
        date = item.findtext("pubDate", default="Дата неизвестна")
        description = item.findtext("description", default="Описание отсутствует")

        html_content += f"""
        <dt>
            <a href="{escape(link, quote=True)}">{escape(title)}</a>
            ({escape(date)})
        </dt>
        <dd>{escape(description)}</dd>
        """

    html_content += """
        </dl>
    </body>
    </html>
    """

    # Сохраняем HTML-файл
    with open("news.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("Новости успешно загружены!")
    print("Количество найденных новостей:", len(items))
    print("Файл news.html создан!")

except Exception as error:
    print("Произошла ошибка:", error)
