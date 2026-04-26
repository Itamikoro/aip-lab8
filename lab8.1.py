strany = {
    "Россия": "Москва",
    "Америка": "Вашингтон",
    "Япония": "Токио",
    "Беларусь": "Минск",
    "Германия": "Берлин",
    "Нидерлинды": "Амстердам",
}

print("Все страны и столицы: ")
for country, stolica in strany.items():
    print(country, " - ", stolica)

n = input("Введите название страны: ")
if n in strany:
    print("Столица ", n, ":", strany[n])
else:
    print("Страна не найдена")


print("Страны в алфавитном порядке: ")
for country in sorted(strany.keys()):
    print(country, ":", strany[country])