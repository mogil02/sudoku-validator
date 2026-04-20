import tkinter as tk
from tkinter import messagebox

from src.sudoku_validator import SudokuValidator


class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проверка корректности поля судоку")
        self.root.resizable(False, False)

        self.validator = SudokuValidator()
        self.entries = []

        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(
            self.root,
            text="Введите значения поля судоку 9x9",
            font=("Arial", 12, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=9, pady=(10, 10))

        grid_frame = tk.Frame(self.root)
        grid_frame.grid(row=1, column=0, columnspan=9, padx=10)

        for row in range(9):
            current_row = []
            for col in range(9):
                entry = tk.Entry(
                    grid_frame,
                    width=3,
                    justify="center",
                    font=("Arial", 14)
                )

                pad_x = (2, 2)
                pad_y = (2, 2)

                if col in (2, 5):
                    pad_x = (2, 8)
                if row in (2, 5):
                    pad_y = (2, 8)

                entry.grid(row=row, column=col, padx=pad_x, pady=pad_y)
                current_row.append(entry)

            self.entries.append(current_row)

        check_button = tk.Button(
            self.root,
            text="Проверить",
            width=15,
            command=self.check_field
        )
        check_button.grid(row=2, column=2, columnspan=2, pady=15)

        clear_button = tk.Button(
            self.root,
            text="Очистить",
            width=15,
            command=self.clear_field
        )
        clear_button.grid(row=2, column=5, columnspan=2, pady=15)

        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 11, "bold")
        )
        self.result_label.grid(row=3, column=0, columnspan=9, pady=(0, 10))

    def get_field_from_entries(self):
        field = []

        for row in range(9):
            current_row = []
            for col in range(9):
                value = self.entries[row][col].get().strip()

                if value == "":
                    raise ValueError("Все ячейки должны быть заполнены.")

                try:
                    number = int(value)
                except ValueError:
                    raise ValueError("Все значения должны быть целыми числами.")

                current_row.append(number)

            field.append(current_row)

        return field

    def check_field(self):
        try:
            field = self.get_field_from_entries()
        except ValueError as error:
            self.result_label.config(text="", fg="black")
            messagebox.showerror("Ошибка ввода", str(error))
            return

        if self.validator.is_valid(field):
            self.result_label.config(
                text="Поле судоку корректно.",
                fg="green"
            )
        else:
            self.result_label.config(
                text="Поле судоку некорректно.",
                fg="red"
            )

    def clear_field(self):
        for row in self.entries:
            for entry in row:
                entry.delete(0, tk.END)

        self.result_label.config(text="", fg="black")


def main():
    root = tk.Tk()
    app = SudokuApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()