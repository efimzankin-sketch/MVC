from model import TaskModel
from view import ConsoleView
from controller import TaskController

if __name__ == "__main__":
    TaskController(TaskModel(), ConsoleView()).run()
