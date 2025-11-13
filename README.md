# PS03 - Парсинг сайта randomword.com с BeautifulSoup

Проект демонстрирует парсинг веб-сайта с использованием библиотек `requests` и `BeautifulSoup4` для извлечения данных о случайных английских словах.

## 🎯 Основная функциональность

Проект парсит сайт [randomword.com](https://randomword.com/) и извлекает:
- **Случайное английское слово** из элемента `<div id="random_word">`
- **Определение слова** из элемента `<div id="random_word_definition">`

## 🔍 Как работает парсинг

### Технологии
- **requests** - для HTTP-запросов к сайту
- **BeautifulSoup4** - для парсинга HTML-контента
- **googletrans** - для перевода слов и определений на русский язык

### Процесс парсинга

```python
def get_words():
    url = "https://randomword.com/"
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")
    
    # Извлечение слова по ID элемента
    english_word = soup.find("div", id="random_word").text.strip()
    
    # Извлечение определения по ID элемента
    english_definition = soup.find("div", id="random_word_definition").text.strip()
```

### Структура HTML на сайте

Сайт randomword.com использует простую структуру с элементами, имеющими уникальные ID:
- `random_word` - содержит случайное английское слово
- `random_word_definition` - содержит определение этого слова

BeautifulSoup находит эти элементы по их ID и извлекает текстовое содержимое.

## 📦 Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/ergon73/Zerocoder-Python-PS03.git
cd Zerocoder-Python-PS03
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

## 🚀 Запуск

```bash
python ps03_word_game.py
```

## 📋 Зависимости

- `requests` - HTTP-библиотека для Python
- `beautifulsoup4` - библиотека для парсинга HTML/XML
- `googletrans==3.1.0a0` - библиотека для перевода текста

## 🎮 Игра

После парсинга данных программа:
1. Переводит слово и определение на русский язык
2. Показывает русское определение пользователю
3. Предлагает угадать русское слово

## 📝 Пример работы парсера

```
Определение (по-русски):
чрезмерная сухость во рту

[Подсказка] Английское слово: xerostomia
```

## 🔧 Обработка ошибок

Программа включает обработку исключений для случаев:
- Проблем с сетевым подключением
- Изменения структуры HTML на сайте
- Ошибок при переводе текста

## 📄 Лицензия

Этот проект создан в рамках учебного задания PS03.

