countries = {"Россия": "Москва",
            "Франция": "Париж",
            "Германия": "Берлин",
            "Италия": "Рим",
            "Испания": "Мадрид",
            "Великобритания": "Лондон",
            "Япония": "Токио",
            "Китай": "Пекин",
            "Индия": "Нью-Дели",
            "Бразилия": "Бразилиа"}
print("--- Страны и их столицы ---")
for count, cap in countries.items():
    print(f"{count} - {cap}")

print("--- Поиск столицы по запросу ---")
ab = input("Введите название страны: ")
cap = countries.get(ab)
if cap:
    print(f"Столица {cap}")
else:
    print("Столицы такой страны пока что нет")

print("--- Сортировка ---")
for country in sorted(countries.keys()):
    print(country, " - ", countries[country])
