c = {
    1: "АВЕИНОРСТ",
    2: "ДКЛМПУ",
    3: "БГЁЬЯ",
    4: "ЙЫ",
    5: "ЖЗХЦЧ",
    8: "ШЭЮ",
    10: "ФЩЪ"
}

lc = {}
for count, ls in c.items():
    for l in ls:
        lc[l] = count

w = input("Введите слово: ").upper()
total = 0

for l in w:
    if l in lc:
        total += lc[l]

print("Стоимость слова :", w, "=", total, "очков")