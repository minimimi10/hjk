import tkinter as tk
from tkinter import messagebox, filedialog

def generate_multiplication_table():
    # Очищаем предыдущую таблицу
    for widget in table_frame.winfo_children():
        widget.destroy()

    # Получаем ввод пользователя и обрабатываем ошибки
    try:
        N = int(entry.get())
        if N <= 0:
            raise ValueError("Число должно быть положительным")
        if N > 20:
            messagebox.showwarning("Предупреждение", "Число слишком большое. Максимум — 20")
            return
    except ValueError as e:
        if "invalid literal" in str(e):
            messagebox.showerror("Ошибка", "Пожалуйста, введите целое число")
        else:
            messagebox.showerror("Ошибка", str(e))
        return

    # Создаём заголовки строк (левый столбец)
    tk.Label(table_frame, text="×", font=("Arial", 10, "bold"),
             borderwidth=1, relief="solid", width=5, height=2,
             padx=10, pady=5, anchor="center").grid(row=0, column=0)

    # Заголовки столбцов (верхняя строка)
    for j in range(1, N + 1):
        tk.Label(table_frame, text=str(j), font=("Arial", 10, "bold"),
                 borderwidth=1, relief="solid", width=5, height=2,
                 padx=10, pady=5, anchor="center").grid(row=0, column=j)

    # Заполняем таблицу умножения
    for i in range(1, N + 1):
        # Заголовки строк
        tk.Label(table_frame, text=str(i), font=("Arial", 10, "bold"),
                 borderwidth=1, relief="solid", width=5, height=2,
                 padx=10, pady=5, anchor="center").grid(row=i, column=0)
        # Значения таблицы с подсветкой
        for j in range(1, N + 1):
            result = i * j
            color = "lightgreen" if result % 2 == 0 else "lightblue"
            tk.Label(table_frame, text=str(result), font=("Arial", 10),
                     bg=color, borderwidth=1, relief="solid", width=5, height=2,
                     padx=10, pady=5, anchor="center").grid(row=i, column=j)

def save_table():
    try:
        N = int(entry.get())
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if not filename:
            return
        with open(filename, "w", encoding="utf-8") as f:
            # Заголовки
            f.write("×," + ",".join(str(i) for i in range(1, N + 1)) + "\n")
            # Строки таблицы
            for i in range(1, N + 1):
                row = [str(i * j) for j in range(1, N + 1)]
                f.write(str(i) + "," + ",".join(row) + "\n")
        messagebox.showinfo("Успех", f"Таблица сохранена в {filename}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

# Создаём главное окно
root = tk.Tk()
root.title("Таблица умножения")
root.geometry("800x600")

# Фрейм для ввода
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Введите число N:", font=("Arial", 12)).pack(side=tk.LEFT)
entry = tk.Entry(input_frame, width=10, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=5)

tk.Button(input_frame, text="Построить таблицу", font=("Arial", 12),
         command=generate_multiplication_table).pack(side=tk.LEFT)
tk.Button(input_frame, text="Сохранить в CSV", font=("Arial", 12),
         command=save_table).pack(side=tk.LEFT, padx=5)

#
