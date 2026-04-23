from pathlib import Path
from datetime import datetime
perem = True
diary = Path("diary.txt")

while perem == True:
    print("\nВыберете действие:")
    print("1.Добавить новую запись")
    print("2.Показать все записи")
    print("3.Отчистить журнал")
    print("4.Выход")
    choice = input ("")
#------------------------------------------------------Добавить новую запись---------------------------------------------------------------
    if choice == "1":
        while True:
            print("\n--- Добавление новой записи ---")
            dat = input("Введите дату (ГГГГ-ММ-ДД): ")
            try:
                datetime.strptime(dat, "%Y-%m-%d") #Шаблон
                break
            except ValueError:
                print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД")
        text = input("Введите текст наблюдения: ")
        while text == "":
            text = input("Текст не может быть пустым. Введите текст: ")
        while True:
            value = input("Введите оценку (1-10): ")
            try:
                value = int(value)
                if 1 <= value <= 10:
                    break
                else:
                    print("Ошибка: оценка должна быть от 1 до 10")
            except ValueError:
                print("Ошибка: введите целое число")
        with open(diary, "a", encoding="utf-8") as f: #доб. В конец
            f.write(f"{dat} | {value} | {text}\n")
#--------------------------------------------------------Показать все записи-------------------------------------------------------------
    elif choice == "2":
        print("\n--- Все записи ---")
        with open(diary, "r", encoding="utf-8") as f: #чтение
                break

            lines = f.readlines()
        
        if len(lines) == 0:
            print("Журнал пуст.")
            continue
        
        entries = []
        total_value = 0
        
        for line in lines:
            if line:  # если строка не пустая
                parts = line.split(" | ")
                if len(parts) == 3:
                    dat, value, text = parts
                    entries.append([dat, value, text])
                    total_value += int(value)
        
        # Выводим таблицу
        print("\n+" + "-" * 12 + "+" + "-" * 9 + "+" + "-" * 30 + "+")
        print(f"| {'Дата':^10} | {'Оценка':^7} | {'Текст':^28} |")
        print("+" + "-" * 12 + "+" + "-" * 9 + "+" + "-" * 30 + "+")
        
        for entry in entries:
            dat, value, text = entry
            # Ограничиваем длину текста для красивой таблицы
            if len(text) > 28:
                text = text[:25] + "..."
            print(f"| {dat:<10} | {value:^7} | {text:<28} |")
        
        print("+" + "-" * 12 + "+" + "-" * 9 + "+" + "-" * 30 + "+")
        
        # Статистика
        count = len(entries)
        average = total_value / count
        print(f"\nСтатистика:")
        print(f"Всего записей: {count}")
        print(f"Средняя оценка: {average}")

    elif choice == "3":
        print("\n--- Очистка журнала ---")
 
        with open(diary, "w", encoding="utf-8") as f:
            pass  # просто открыли и закрыли, файл стал пустым
        print("Журнал успешно очищен!")
        

    
    elif choice == "4":
        perem =False
    else:
        print("ОШИБКА! Попробуйте ещё раз.")
        continue
