import random
import matplotlib.pyplot as plt
import math
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# Сортировка вставками (сравнения и перестановки как обмены)
def insertion_sort(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    for i in range(1, n):
        for j in range(i, 0, -1):  # Сравниваем и обмениваем соседние элементы
            comparisons += 1
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]  # Обмен
                swaps += 1
            else:
                break
    return comparisons, swaps

# Сортировка отбором (сравнения и перестановки)
def selection_sort(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]  # Обмен
            swaps += 1
    return comparisons, swaps

# Пузырьковая сортировка (сравнения и перестановки)
def bubble_sort(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Обмен
                swaps += 1
    return comparisons, swaps

# Генерация случайного массива с уникальными числами от 1 до size
def generate_random_array(size):
    return random.sample(range(1, size + 1), size)

# Проведение эксперимента для одного массива
def run_single_experiment(size, text_widget):
    original = generate_random_array(size)
    arr_ins = original.copy()
    arr_sel = original.copy()
    arr_bub = original.copy()
    
    text_widget.delete(1.0, tk.END)
    
    text_widget.insert(tk.END, f"Исходный массив (размер {size}):\n", "bold")
    text_widget.insert(tk.END, f"{original}\n\n")
    
    comp_ins, swap_ins = insertion_sort(arr_ins)
    text_widget.insert(tk.END, "Вставка (отсортированный):\n", "bold")
    text_widget.insert(tk.END, f"{arr_ins}\n")
    text_widget.insert(tk.END, f"Сравнения: {comp_ins}, Перестановки: {swap_ins}\n\n", "bold")
    
    comp_sel, swap_sel = selection_sort(arr_sel)
    text_widget.insert(tk.END, "Отбор (отсортированный):\n", "bold")
    text_widget.insert(tk.END, f"{arr_sel}\n")
    text_widget.insert(tk.END, f"Сравнения: {comp_sel}, Перестановки: {swap_sel}\n\n", "bold")
    
    comp_bub, swap_bub = bubble_sort(arr_bub)
    text_widget.insert(tk.END, "Пузырьковая (отсортированный):\n", "bold")
    text_widget.insert(tk.END, f"{arr_bub}\n")
    text_widget.insert(tk.END, f"Сравнения: {comp_bub}, Перестановки: {swap_bub}\n", "bold")
    
    return comp_ins, swap_ins, comp_sel, swap_sel, comp_bub, swap_bub

# Проведение экспериментов для графиков
def run_experiments(sizes):
    ins_comp, ins_swap = [], []
    sel_comp, sel_swap = [], []
    bub_comp, bub_swap = [], []
    
    for size in sizes:
        original = generate_random_array(size)
        arr_ins = original.copy()
        arr_sel = original.copy()
        arr_bub = original.copy()
        
        comp_ins, swap_ins = insertion_sort(arr_ins)
        comp_sel, swap_sel = selection_sort(arr_sel)
        comp_bub, swap_bub = bubble_sort(arr_bub)
        
        ins_comp.append(comp_ins)
        ins_swap.append(swap_ins)
        sel_comp.append(comp_sel)
        sel_swap.append(swap_sel)
        bub_comp.append(comp_bub)
        bub_swap.append(swap_bub)
    
    return ins_comp, ins_swap, sel_comp, sel_swap, bub_comp, bub_swap

# Построение графиков
def plot_results(sizes, ins_comp, ins_swap, sel_comp, sel_swap, bub_comp, bub_swap):
    # Абсолютные значения: Сравнения
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, ins_comp, label="Вставка (сравнения)", marker='o')
    plt.plot(sizes, sel_comp, label="Отбор (сравнения)", marker='o')
    plt.plot(sizes, bub_comp, label="Пузырьковая (сравнения)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Число сравнений")
    plt.legend()
    plt.title("Абсолютные значения: Сравнения")
    plt.grid(True)
    plt.show()
    
    # Абсолютные значения: Перестановки
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, ins_swap, label="Вставка (перестановки)", marker='o')
    plt.plot(sizes, sel_swap, label="Отбор (перестановки)", marker='o')
    plt.plot(sizes, bub_swap, label="Пузырьковая (перестановки)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Число перестановок")
    plt.legend()
    plt.title("Абсолютные значения: Перестановки")
    plt.grid(True)
    plt.show()
    
    # Нормированные значения: Сравнения
    norm_ins_comp = [c / s for c, s in zip(ins_comp, sizes)]
    norm_sel_comp = [c / s for c, s in zip(sel_comp, sizes)]
    norm_bub_comp = [c / s for c, s in zip(bub_comp, sizes)]
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, norm_ins_comp, label="Вставка (сравнения)", marker='o')
    plt.plot(sizes, norm_sel_comp, label="Отбор (сравнения)", marker='o')
    plt.plot(sizes, norm_bub_comp, label="Пузырьковая (сравнения)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Нормированное число сравнений")
    plt.legend()
    plt.title("Нормированные значения: Сравнения")
    plt.grid(True)
    plt.show()
    
    # Нормированные значения: Перестановки
    norm_ins_swap = [s / sz for s, sz in zip(ins_swap, sizes)]
    norm_sel_swap = [s / sz for s, sz in zip(sel_swap, sizes)]
    norm_bub_swap = [s / sz for s, sz in zip(bub_swap, sizes)]
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, norm_ins_swap, label="Вставка (перестановки)", marker='o')
    plt.plot(sizes, norm_sel_swap, label="Отбор (перестановки)", marker='o')
    plt.plot(sizes, norm_bub_swap, label="Пузырьковая (перестановки)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Нормированное число перестановок")
    plt.legend()
    plt.title("Нормированные значения: Перестановки")
    plt.grid(True)
    plt.show()
    
    # Логарифмические значения: Сравнения
    log_ins_comp = [math.log(c + 1) for c in ins_comp]
    log_sel_comp = [math.log(c + 1) for c in sel_comp]
    log_bub_comp = [math.log(c + 1) for c in bub_comp]
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, log_ins_comp, label="Вставка (сравнения)", marker='o')
    plt.plot(sizes, log_sel_comp, label="Отбор (сравнения)", marker='o')
    plt.plot(sizes, log_bub_comp, label="Пузырьковая (сравнения)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Логарифм числа сравнений")
    plt.legend()
    plt.title("Логарифмические значения: Сравнения")
    plt.grid(True)
    plt.show()
    
    # Логарифмические значения: Перестановки
    log_ins_swap = [math.log(s + 1) for s in ins_swap]
    log_sel_swap = [math.log(s + 1) for s in sel_swap]
    log_bub_swap = [math.log(s + 1) for s in bub_swap]
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, log_ins_swap, label="Вставка (перестановки)", marker='o')
    plt.plot(sizes, log_sel_swap, label="Отбор (перестановки)", marker='o')
    plt.plot(sizes, log_bub_swap, label="Пузырьковая (перестановки)", marker='o')
    plt.xlabel("Размер массива")
    plt.ylabel("Логарифм числа перестановок")
    plt.legend()
    plt.title("Логарифмические значения: Перестановки")
    plt.grid(True)
    plt.show()

# Функция для запуска эксперимента
def start_single_experiment(entry, text_widget):
    try:
        size = int(entry.get())
        if size <= 0:
            raise ValueError("Размер должен быть положительным")
        run_single_experiment(size, text_widget)
    except ValueError as e:
        messagebox.showerror("Ошибка", f"Некорректный ввод: {e}. Введите целое положительное число.")

# Функция для запуска экспериментов для графиков
def start_graph_experiments(entry):
    try:
        sizes = [47, 92, 182, 363, 729, 1470, 2977]
        ins_comp, ins_swap, sel_comp, sel_swap, bub_comp, bub_swap = run_experiments(sizes)
        plot_results(sizes, ins_comp, ins_swap, sel_comp, sel_swap, bub_comp, bub_swap)
    except ValueError as e:
        messagebox.showerror("Ошибка", f"Некорректный ввод: {e}")

# Функция для копирования текста в буфер обмена
def copy_to_clipboard(text_widget):
    text = text_widget.get(1.0, tk.END)
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Успех", "Текст скопирован в буфер обмена!")

# Создание GUI
root = tk.Tk()
root.title("Анализ алгоритмов сортировки")
root.geometry("800x600")
root.configure(bg="#1d1e20")
root.resizable(True, True)

style = ttk.Style()
style.configure("TLabel", font=("Segoe UI", 13), foreground="#e0e0e0", background="#1d1e20")
style.configure("TButton", font=("Segoe UI", 13), padding=10)
style.map("TButton",
    background=[("active", "#3b3c3e"), ("!active", "#2c2d2f")],
    foreground=[("active", "#000000"), ("!active", "#000000")])

frame = tk.Frame(root, bg="#252628", bd=1, relief="flat")
frame.pack(padx=20, pady=20, fill="both", expand=True)

title_label = ttk.Label(frame, text="Анализ сортировок", font=("Segoe UI", 13, "bold"), background="#252628")
title_label.pack(pady=(10, 10))

label = ttk.Label(frame, text="Введите размер массива:", background="#252628")
label.pack(pady=5)

entry = ttk.Entry(frame, width=20, font=("Segoe UI", 13), justify="center", background="#2c2d2f", foreground="#000000")
entry.pack(pady=5)
entry.insert(0, "47")

button_frame = tk.Frame(frame, bg="#252628")
button_frame.pack(pady=10)

button_single = ttk.Button(button_frame, text="Показать сортировку", command=lambda: start_single_experiment(entry, text_area))
button_single.pack(side="left", padx=5)

button_graphs = ttk.Button(button_frame, text="Построить графики", command=lambda: start_graph_experiments(entry))
button_graphs.pack(side="left", padx=5)

button_copy = ttk.Button(button_frame, text="Копировать в буфер", command=lambda: copy_to_clipboard(text_area))
button_copy.pack(side="left", padx=5)

text_area = scrolledtext.ScrolledText(frame, font=("Consolas", 13), bg="#2c2d2f", fg="#e0e0e0", bd=1, relief="flat")
text_area.pack(pady=10, fill="both", expand=True)

text_area.tag_configure("bold", font=("Consolas", 13, "bold"))

root.mainloop()