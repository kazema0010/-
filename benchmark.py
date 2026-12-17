# Сравнение скорости автоматов Мура и Мили
import time
from turnstile import MooreMachine, MealyMachine

events = ["карта", "толкнуть", "пройти", "карта", "карта",
          "толкнуть", "пройти", "пройти", "карта", "толкнуть"]
N = 10000

moore = MooreMachine()
start = time.time()
for i in range(N):
    for e in events:
        moore.step(e)
        moore.get_output()
t_moore = time.time() - start

mealy = MealyMachine()
start = time.time()
for i in range(N):
    for e in events:
        mealy.process(e)
t_mealy = time.time() - start

print("Мур:", round(t_moore, 4), "сек")
print("Мили:", round(t_mealy, 4), "сек")
