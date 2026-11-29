# To-Do MVC

Консольний застосунок «Список завдань», реалізований за шаблоном **MVC (Model-View-Controller)** на Python.

## Ролі компонентів

| Компонент | Файл | Відповідальність |
|-----------|------|------------------|
| Model | `model.py` | Зберігає завдання, містить бізнес-правила (додати, позначити, видалити). Не залежить від View. |
| View | `view.py` | Відображає список і меню, зчитує введення користувача. Без логіки. |
| Controller | `controller.py` | Отримує дії від View, змінює Model, оновлює View. |

## Схема взаємодії

```
Користувач → View → Controller → Model
                         ↓
Користувач ← View ← Controller
```

## Запуск

```bash
python main.py
```

## Тести

```bash
pip install pytest
pytest
```

## Структура

```
todo-mvc/
├── model.py
├── view.py
├── controller.py
├── main.py
├── tests/
│   └── test_model.py
└── README.md
```
