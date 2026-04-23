from pathlib import Path
from datetime import datetime
import json

perem = True
diary = Path("diary.txt")

while perem == True:
    print("\n Выберите действие:")
    print("1. Создать новую заметку")
    print("2. Показать все заметки")
    print("3. Найти заметку по дате")
    print("4. Выход")
    choice = input("")
    
    if choice == "1":
        print("\n--- Создание новой заметки ---")
       
        day = datetime.now().date()
        name_text = input("Введите название заметки: ")
        while name_text == "":
            name_text = input("Заголовок не может быть пустым. Введите название: ")
        text = input("Введите текст: ")
        while text == "":
            text = input("Текст не может быть пустым. Введите название: ")
        
         # Загружаем существующие заметки
        try:
            with open("data.json", "r", encoding="utf-8") as file:
                all_notes = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            all_notes = []

        data = {
            "name_text": name_text,
            "text": text,
            "day": str(day)
        }
        all_notes.append(data)
        with open("data.json", "w", encoding="utf-8") as file: 
            json.dump(all_notes, file, ensure_ascii=False, indent=2)

    
    elif choice == "2":
        print("\n--- Все записи ---")
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                loaded_data = json.load(f)
        except FileNotFoundError:
            print("Журнал пуст.")
            continue
        
        if len(loaded_data) == 0:
            print("Журнал пуст.")
            continue
        
                    
        print("\n+------------+-----------+--------------------------------+")
        print("|    Дата    | Заголовок |             Текст              |")
        print("+------------+-----------+--------------------------------+")
        
        for note in loaded_data:
            day = note["day"]
            name_text = note["name_text"]
            text = note["text"]
            if len(text) > 28:
                text = text[:25] + "..."
            if len(name_text) > 10:
                name_text = name_text[:8] + ".."
            print(f"| {day:<10} | {name_text:^10}| {text:<28}   |")
        
        print("+------------+-----------+--------------------------------+")
        
        count = len(loaded_data)
        if count > 0:
            print(f"Всего заметок: {count}")

    
    elif choice == "3":
        print("\n--- Поиск заметки по дате ---")
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                loaded_data = json.load(f)
        except FileNotFoundError:
            print("Журнал пуст.")
            continue
        while True:
            data_day = input("Введите дату(в формате ДД.ММ.ГГГГ): ")

            try:
                # Парсим дату в формате ДД.ММ.ГГГГ
                date_obj = datetime.strptime(data_day, "%d.%m.%Y")
                # Преобразуем в формат как в файле (ГГГГ-ММ-ДД)
                formatted_date = date_obj.strftime("%Y-%m-%d")
                break
            except ValueError:
                print("Ошибка: неверный формат даты. Используйте ДД.ММ.ГГГГ (например, 21.04.2026)")
                continue

        print("\n+------------+-----------+--------------------------------+")
        print("|    Дата    | Заголовок |             Текст              |")
        print("+------------+-----------+--------------------------------+")

        count = 0
        for note in loaded_data:
            day = note["day"]
            if day == str(formatted_date):    
                count +=1    
                name_text = note["name_text"]
                text = note["text"]
                if len(text) > 28:
                    text = text[:25] + "..."
                if len(name_text) > 10:
                    name_text = name_text[:8] + ".."
                print(f"| {day:<10} | {name_text:^10}| {text:<28}   |")
        
        print("+------------+-----------+--------------------------------+")
        
        
        if count > 0:
            print(f"Всего заметок на {formatted_date}: {count}")
        else:
            print(f"Заметок нет.")
    


        
    
    elif choice == "4":
        perem = False
    
    else:
        print("Ошибка! Попробуйте ещё раз.")