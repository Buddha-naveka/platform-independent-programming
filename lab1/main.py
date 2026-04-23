from datetime import date #Данный модуль позволяет работать с датой
#Ввод данных
name =input("Введите ваше имя: ")
surname =input("Введите вашу фамилию: ")
age = int(input("Введите ваш год рождения: "))
height = float(input("Введите ваш рост: "))
#Находим свой возраст
today = date.today().year
age = int(today) - age
#Вывод
print("\n")
print("*"*50)
print("*" + " " *20 + "Ваша Визитка" + " " *20 + "*")
print("*"*50)
print("Имя: "+ name)
print("Фамилия: "+ surname)
print("Возраст: "+ str(age))
print("Рост: "+ str(height))
print("*"*50)
