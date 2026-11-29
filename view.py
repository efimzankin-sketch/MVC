class ConsoleView:
    """View: тільки відображення і введення, без логіки."""

    def show_menu(self):
        print("\n1) Додати  2) Позначити виконаним  3) Видалити  0) Вихід")
        return input("Оберіть дію: ")

    def show_tasks(self, tasks):
        print("\nЗавдання:")
        if not tasks:
            print("  (порожньо)")
        for i, t in enumerate(tasks, 1):
            mark = "x" if t.done else " "
            print(f"  {i}. [{mark}] {t.title}")

    def ask(self, text):
        return input(text)

    def show_message(self, text):
        print(text)
