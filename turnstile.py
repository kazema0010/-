# Турникет метро: автомат Мура и автомат Мили

# переходы: (состояние, событие) -> новое состояние
transitions = {
    ("Закрыт", "карта"): "Открыт",
    ("Закрыт", "толкнуть"): "Ошибка",
    ("Закрыт", "пройти"): "Ошибка",
    ("Открыт", "карта"): "Открыт",
    ("Открыт", "толкнуть"): "Открыт",
    ("Открыт", "пройти"): "Закрыт",
    ("Ошибка", "карта"): "Закрыт",
    ("Ошибка", "толкнуть"): "Ошибка",
    ("Ошибка", "пройти"): "Ошибка",
}

# Мур: действие зависит только от состояния
moore_actions = {
    "Закрыт": "горит красный",
    "Открыт": "горит зелёный",
    "Ошибка": "сирена",
}

# Мили: действие зависит от состояния и события
mealy_actions = {
    ("Закрыт", "карта"): "открыть",
    ("Закрыт", "толкнуть"): "сирена",
    ("Закрыт", "пройти"): "сирена",
    ("Открыт", "карта"): "ничего",
    ("Открыт", "толкнуть"): "пропустить",
    ("Открыт", "пройти"): "закрыть",
    ("Ошибка", "карта"): "сбросить ошибку",
    ("Ошибка", "толкнуть"): "сирена",
    ("Ошибка", "пройти"): "сирена",
}


class MooreMachine:
    def __init__(self):
        self.state = "Закрыт"

    def step(self, event):
        self.state = transitions[(self.state, event)]

    def get_output(self):
        return moore_actions[self.state]


class MealyMachine:
    def __init__(self):
        self.state = "Закрыт"

    def process(self, event):
        action = mealy_actions[(self.state, event)]
        self.state = transitions[(self.state, event)]
        return action


if __name__ == "__main__":
    events = ["карта", "толкнуть", "пройти", "пройти", "карта"]
    moore = MooreMachine()
    mealy = MealyMachine()
    for e in events:
        moore.step(e)
        print(e, "| Мур:", moore.state, "-", moore.get_output(),
              "| Мили:", mealy.process(e))
