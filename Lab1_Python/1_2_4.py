import math


def calculate_y(x_deg):
    x_rad = math.radians(x_deg)

    # Перша гілка
    if -1 < x_deg <= 1:
        tg = math.tan(x_rad)

        if tg < 0:
            raise ValueError("tan(x) < 0, обчислення неможливе")

        inner = 1 - math.sqrt(tg)
        if inner < 0:
            raise ValueError("помилка підкореневого виразу")

        return "гілка 1", math.sqrt(inner)

    # Друга гілка
    elif x_deg < -10:
        tg = math.tan(x_rad)

        if 1 + tg <= 0:
            raise ValueError("логарифм не існує")

        denom = math.log2(1 + tg)

        if denom == 0:
            raise ValueError("ділення на нуль")

        return "гілка 2", math.exp(x_deg) / denom

    else:
        raise ValueError("x не входить в область визначення")


print("Програма запущена. Введіть 'exit' для виходу.")

while True:
    user_input = input("Введіть x: ")

    if user_input.lower() == "exit":
        print("Роботу програми завершено.")
        break

    try:
        x = float(user_input)
        branch, y = calculate_y(x)

        print("Використано:", branch)
        print("Результат:", y)

    except Exception as e:
        print("Помилка:", e)