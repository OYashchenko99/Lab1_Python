import math

EPS = 1e-12


def знаменник(k, x_deg):
    total = 0
    for j in range(1, k + 1):
        angle = math.radians(j * x_deg)
        total += ((-1) ** (j + 1)) * math.sin(angle)
    return total


# FOR 

def sum_for(n, x_deg):
    s = 0

    for k in range(1, n + 1):
        denom = знаменник(k, x_deg)

        if abs(denom) < EPS:
            raise ValueError(f"Ділення на 0 при k={k}")

        term = ((-1) ** (k + 1)) * math.factorial(n - k) / denom
        s += term

    return s


# WHILE

def sum_while(n, x_deg):
    s = 0
    k = 1

    while k <= n:
        denom = знаменник(k, x_deg)

        if abs(denom) < EPS:
            raise ValueError(f"Ділення на 0 при k={k}")

        term = ((-1) ** (k + 1)) * math.factorial(n - k) / denom
        s += term
        k += 1

    return s


# РЕКУРСІЯ 

def sum_rec(n, x_deg, k=1):
    if k > n:
        return 0

    denom = знаменник(k, x_deg)

    if abs(denom) < EPS:
        raise ValueError(f"Ділення на 0 при k={k}")

    term = ((-1) ** (k + 1)) * math.factorial(n - k) / denom

    return term + sum_rec(n, x_deg, k + 1)


# MAIN 

print("Завдання 3")
print("Обчислення суми трьома способами")

try:
    n = int(input("Введіть n: "))
    x = float(input("Введіть x (у градусах): "))

    print("\n--- FOR ---")
    print("S =", sum_for(n, x))

    print("\n--- WHILE ---")
    print("S =", sum_while(n, x))

    print("\n--- РЕКУРСІЯ ---")
    print("S =", sum_rec(n, x))

except Exception as e:
    print("Помилка:", e)