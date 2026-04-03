import math
import tkinter as tk
from tkinter import messagebox


def calculate_y(x_deg):
    x_rad = math.radians(x_deg)

    # Перша гілка
    if -1 < x_deg <= 1:
        tg = math.tan(x_rad)

        if tg < 0:
            raise ValueError("У першій гілці tan(x) < 0, тому sqrt(tan(x)) не існує.")

        inner = 1 - math.sqrt(tg)
        if inner < 0:
            raise ValueError("У першій гілці вираз під коренем < 0.")

        y = math.sqrt(inner)
        branch = "y = sqrt(1 - sqrt(tan(x))), якщо -1 < x <= 1"
        return branch, y

    # Друга гілка
    elif x_deg < -10:
        cos_x = math.cos(x_rad)
        if abs(cos_x) < 1e-12:
            raise ValueError("tan(x) не існує, бо cos(x) = 0.")

        tg = math.tan(x_rad)
        log_arg = 1 + tg

        if log_arg <= 0:
            raise ValueError("У другій гілці 1 + tan(x) <= 0, логарифм не існує.")

        denom = math.log2(log_arg)
        if abs(denom) < 1e-12:
            raise ValueError("Знаменник дорівнює 0.")

        y = math.exp(x_deg) / denom
        branch = "y = e^x / log2(1 + tan(x)), якщо x < -10"
        return branch, y

    else:
        raise ValueError("x не належить області визначення функції.")


def on_calculate():
    try:
        x_deg = float(entry_x.get().replace(",", "."))
        branch, y = calculate_y(x_deg)

        label_branch_value.config(text=branch)
        label_result_value.config(text=f"{y:.10f}")

    except ValueError as e:
        messagebox.showerror("Помилка", str(e))
        label_branch_value.config(text="-")
        label_result_value.config(text="-")
    except Exception:
        messagebox.showerror("Помилка", "Неправильне введення.")
        label_branch_value.config(text="-")
        label_result_value.config(text="-")


root = tk.Tk()
root.title("Лабораторна 1 - Завдання 1 - Варіант 4")
root.geometry("600x300")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Знаходження значень складної функції (варіант 4)",
    font=("Arial", 14, "bold")
)
title.pack(pady=10)

frame_input = tk.Frame(root)
frame_input.pack(pady=10)

label_x = tk.Label(frame_input, text="Введіть x (у градусах):", font=("Arial", 12))
label_x.grid(row=0, column=0, padx=5, pady=5)

entry_x = tk.Entry(frame_input, font=("Arial", 12), width=20)
entry_x.grid(row=0, column=1, padx=5, pady=5)

btn_calc = tk.Button(root, text="Обчислити", font=("Arial", 12), command=on_calculate)
btn_calc.pack(pady=10)

frame_output = tk.Frame(root)
frame_output.pack(pady=10)

label_branch = tk.Label(frame_output, text="Використана підфункція:", font=("Arial", 12, "bold"))
label_branch.grid(row=0, column=0, sticky="w", padx=5, pady=5)

label_branch_value = tk.Label(frame_output, text="-", font=("Arial", 12), wraplength=500, justify="left")
label_branch_value.grid(row=1, column=0, sticky="w", padx=5, pady=5)

label_result = tk.Label(frame_output, text="Результат y:", font=("Arial", 12, "bold"))
label_result.grid(row=2, column=0, sticky="w", padx=5, pady=5)

label_result_value = tk.Label(frame_output, text="-", font=("Arial", 12))
label_result_value.grid(row=3, column=0, sticky="w", padx=5, pady=5)

root.mainloop()