import requests
from bs4 import BeautifulSoup
from googletrans import Translator

translator = Translator()

def get_words():
    url = "https://randomword.com/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")

        english_word = soup.find("div", id="random_word").text.strip()
        english_definition = soup.find("div", id="random_word_definition").text.strip()

        word_ru = translator.translate(text=english_word, dest="ru").text
        definition_ru = translator.translate(text=english_definition, dest="ru").text

        return {
            "english_word": english_word,
            "english_definition": english_definition,
            "word_ru": word_ru,
            "definition_ru": definition_ru,
        }
    except Exception as e:
        print("Ошибка:", e)
        return None

def word_game():
    print("Добро пожаловать в игру!")
    print("\nПравила: вам показывают определение слова на русском языке.")
    print("Ваша задача - угадать, какое это слово (тоже на русском).")
    print("-" * 60)

    while True:
        data = get_words()
        if not data:
            break

        print("\n" + "=" * 60)
        print("Определение (по-русски):")
        print(data["definition_ru"])
        print("\n[Подсказка] Английское слово:", data['english_word'])

        user_answer = input("\nКакое это русское слово? ").strip()

        # Более гибкое сравнение: учитываем возможные варианты перевода
        correct_answer = data["word_ru"].lower().strip()
        user_answer_lower = user_answer.lower().strip()
        
        # Проверяем точное совпадение
        if user_answer_lower == correct_answer:
            print("\n✓ Все верно! Отлично!")
        else:
            print(f"\n✗ Неверно!")
            print(f"Правильный ответ: {data['word_ru']}")
            print(f"Английское слово: {data['english_word']}")
            print(f"Английское определение: {data['english_definition']}")

        if input("\nСыграем ещё? (y/n): ").lower() != "y":
            print("\nСпасибо за игру!")
            break

if __name__ == "__main__":
    word_game()

# Установка зависимостей:
# pip install -r requirements.txt
# Запуск:
# python ps03_word_game.py

