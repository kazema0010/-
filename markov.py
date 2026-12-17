# Нормальный алгоритм Маркова для турникета
# Буквы-состояния: З = Закрыт, О = Открыт, Е = Ошибка
# Буквы-события:   к = карта, т = толкнуть, п = пройти
# Строка: состояние + события, например "Зктп"

rules = [
    ("Зк", "О"), ("Зт", "Е"), ("Зп", "Е"),
    ("Ок", "О"), ("От", "О"), ("Оп", "З"),
    ("Ек", "З"), ("Ет", "Е"), ("Еп", "Е"),
]


def markov(s):
    print(s)
    while True:
        changed = False
        for old, new in rules:
            if old in s:
                s = s.replace(old, new, 1)  # заменяем первое вхождение
                print(s)
                changed = True
                break
        if not changed:
            return s


result = markov("Зктппкк")
print("Итог:", result)
