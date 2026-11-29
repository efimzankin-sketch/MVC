class Task:
    def __init__(self, title):
        self.title = title
        self.done = False


class TaskModel:
    """Model: дані та бізнес-логіка. Нічого не знає про консоль."""

    def __init__(self):
        self._tasks = []

    def add(self, title):
        if not title.strip():
            raise ValueError("Назва не може бути порожньою")
        self._tasks.append(Task(title.strip()))

    def toggle(self, index):
        self._tasks[index].done = not self._tasks[index].done

    def remove(self, index):
        del self._tasks[index]

    def all(self):
        return list(self._tasks)
