class TaskController:
    """Controller: зв'язує Model і View, обробляє дії користувача."""

    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        while True:
            self.view.show_tasks(self.model.all())
            choice = self.view.show_menu()
            try:
                if choice == "1":
                    self.model.add(self.view.ask("Назва: "))
                elif choice == "2":
                    self.model.toggle(int(self.view.ask("Номер: ")) - 1)
                elif choice == "3":
                    self.model.remove(int(self.view.ask("Номер: ")) - 1)
                elif choice == "0":
                    break
                else:
                    self.view.show_message("Невідома дія")
            except (ValueError, IndexError) as e:
                self.view.show_message(f"Помилка: {e}")
