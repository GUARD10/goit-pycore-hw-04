## 🤖 AI Usage Disclaimer / Дісклеймер щодо використання ШІ

🇬🇧 **Note:** Artificial Intelligence (AI) was used **only** for writing this README file and for general consultation and documentation.  
All source code, algorithms, and logic were **written and designed by the author**.

🇺🇦 **Примітка:** Штучний інтелект (AI) використовувався **лише** для створення цього README-файлу та отримання консультацій й оформлення.  
Увесь код, алгоритми та логіка були **написані й продумані автором**.

---

# GoIT Python Core – Homework 4 

[**English**](#english-overview) | [**Українська**](#українська-версія)

---

## English Overview

This repository contains four independent tasks from Homework 6 — *Working with Files and the Modular System*. Each task demonstrates key Python concepts, including file I/O, exception handling, command-line utilities, and modular architecture.

---

## Task 1: Salary Analyzer

The script `task_1/task_1.py` defines a function `total_salary(path)` that reads a text file with developers’ salaries and returns both the **total** and **average** salary.

### 🧮 Example File
```
Alex Korp,3000
Nikita Borisenko,2000
Sitarama Raju,1000
```

### 📘 Function Description
```python
total, average = total_salary("path/to/salary_file.txt")
print(f"Total salary: {total}, Average salary: {average}")
```
**Expected output:**
```
Total salary: 6000, Average salary: 2000
```

### ⚙️ Features
- Uses `with open()` for safe file reading.
- Splits each line using `split(',')`.
- Handles errors if file is missing or contains invalid data.

---

## Task 2: Cats Info Reader

The script `task_2/task_2.py` defines a function `get_cats_info(path)` that reads a text file with cat data and returns a list of dictionaries.

### 🐱 Example File
```
60b90c1c13067a15887e1ae1,Tayson,3
60b90c2413067a15887e1ae2,Vika,1
60b90c2e13067a15887e1ae3,Barsik,2
```

### 📘 Function Description
```python
cats_info = get_cats_info("path/to/cats_file.txt")
print(cats_info)
```
**Expected output:**
```python
[
    {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
    {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
    {"id": "60b90c2e13067a15887e1ae3", "name": "Barsik", "age": "2"}
]
```

### ⚙️ Features
- Uses `with` for safe file operations.
- Handles invalid lines or missing files gracefully.

---

## Task 3: Directory Structure Visualizer (English)

The script `task_3/task_3.py` is a command-line utility that recursively scans a specified directory and displays its structure as a tree. For better readability, directories and files are highlighted in different colors.

### 🚀 Setup and Usage

Since the virtual environment folder (`venv`) is not included in the repository, you need to create it and install the necessary dependencies to test the script.

1. **Navigate to the project's root folder** (if you aren't already there):
   ```bash
   cd path/to/folder/goit-pycore-hw-04
   ```

2. **Create a virtual environment.** This will create a `.venv` folder in the project root to isolate dependencies.
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - **Windows (PowerShell/CMD):**
     ```bash
     .\.venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies.** This command will install all libraries listed in the `requirements.txt` file (in this case, `colorama`).
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the script**, passing the path to the directory you want to analyze. The general command format is:
   ```bash
   python task_3/task_3.py <path_to_directory>
   ```

### 🎯 Usage Examples

- **Display the structure of the entire project** (from the root folder):
  ```bash
  python task_3/task_3.py .
  ```

- **View the structure of a specific subfolder** (e.g., `task_1`):
  ```bash
  python task_3/task_3.py task_1
  ```

---

## Task 4: Assistant Bot CLI

The script `task_4/task_4_main.py` implements a console-based assistant bot that processes user commands and interacts through a command-line interface (CLI).

### 🧠 Supported Commands
| Command | Description |
|----------|-------------|
| `hello` | Greets the user |
| `add [name] [phone]` | Adds a new contact |
| `change [name] [new_phone]` | Updates an existing contact |
| `phone [name]` | Displays a phone number |
| `all` | Shows all saved contacts |
| `exit` / `close` | Exits the program |

### ⚙️ Features
- Modular structure with separate files for handlers and custom exceptions.
- Clean input parsing (`parse_input`).
- Full test coverage with PyTest.

### 💻 Example
```bash
Welcome to the assistant bot!
Enter a command: hello
How can I help you?
Enter a command: add John 12345
Contact added.
Enter a command: phone John
12345
Enter a command: exit
Good bye!
```

---

# Українська версія

## Завдання 1: Аналізатор зарплат

Функція `total_salary(path)` читає текстовий файл із зарплатами розробників і повертає загальну та середню суму.

### 🧮 Приклад файлу
```
Alex Korp,3000
Nikita Borisenko,2000
Sitarama Raju,1000
```

**Очікуваний результат:**
```
Загальна сума: 6000, Середня: 2000
```

---

## Завдання 2: Інформація про котів

Функція `get_cats_info(path)` читає текстовий файл з даними про котів та повертає список словників.

**Приклад результату:**
```python
[
    {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
    {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
    {"id": "60b90c2e13067a15887e1ae3", "name": "Barsik", "age": "2"}
]
```

---

## Завдання 3: Візуалізатор структури директорії

## Завдання 3: Візуалізатор структури директорії (Ukrainian)

Скрипт `task_3/task_3.py` — це консольна утиліта, яка рекурсивно сканує вказану директорію та виводить її структуру у вигляді дерева. Для кращої читабельності імена папок і файлів підсвічуються різними кольорами.

### 🚀 Налаштування та запуск

Оскільки папка з віртуальним середовищем (`venv`) не входить до репозиторію, її потрібно створити вручну та встановити необхідні залежності, щоб протестувати скрипт.

1. **Перейдіть у кореневу директорію проєкту** (якщо ви ще не там):
   ```bash
   cd шлях/до/папки/goit-pycore-hw-04
   ```

2. **Створіть віртуальне середовище.** Це створить папку `.venv` у корені проєкту для ізоляції залежностей:
   ```bash
   python -m venv .venv
   ```

3. **Активуйте віртуальне середовище:**
   - **Windows (PowerShell/CMD):**
     ```bash
     .\.venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Встановіть залежності.** Команда нижче встановить усі бібліотеки, вказані у файлі `requirements.txt` (зокрема, `colorama`):
   ```bash
   pip install -r requirements.txt
   ```

5. **Запустіть скрипт**, передавши шлях до директорії, яку потрібно проаналізувати. Загальний формат команди:
   ```bash
   python task_3/task_3.py <шлях_до_директорії>
   ```

### 🎯 Приклади використання

- **Вивести структуру всього проєкту** (з кореневої папки):
  ```bash
  python task_3/task_3.py .
  ```

- **Переглянути структуру конкретної підпапки** (наприклад, `task_1`):
  ```bash
  python task_3/task_3.py task_1
  ```


---

## Завдання 4: Консольний бот-помічник

`task_4/task_4_main.py` — це консольний бот, який приймає команди користувача та керує контактами.

### 🧠 Підтримувані команди
- `hello` — привітання користувача  
- `add [ім’я] [телефон]` — додати контакт  
- `change [ім’я] [новий телефон]` — змінити контакт  
- `phone [ім’я]` — показати номер  
- `all` — показати всі контакти  
- `exit` / `close` — завершити роботу

### 💻 Приклад
```bash
Welcome to the assistant bot!
Enter a command: hello
How can I help you?
Enter a command: add John 12345
Contact added.
Enter a command: phone John
12345
Enter a command: exit
Good bye!
```

---

## 🧪 Testing

Each task contains automated tests located in corresponding `test_*.py` files.
Run all tests:
```bash
pytest -v
```

---

## 📂 Project Structure (test_3 result)

```
📦 goit-pycore-hw-04
┣━━ .gitignore
┣━━ README.md
┣━━ task_1
┃   ┣━━ __init__.py
┃   ┣━━ task_1.py
┃   ┗━━ test_task_1.py
┣━━ task_2
┃   ┣━━ __init__.py
┃   ┣━━ task_2.py
┃   ┗━━ test_task_2.py
┣━━ task_3
┃   ┣━━ __init__.py
┃   ┣━━ task_3.py
┃   ┗━━ test_task_3.py
┗━━ task_4
    ┣━━ __init__.py
    ┣━━ task_4_command_handlers.py
    ┣━━ task_4_custom_exceptions.py
    ┣━━ task_4_main.py
    ┗━━ test_task_4.py
```

---

## 🏁 Author

Developed by **Роман Кульчицький** as part of **GOIT Python Core** coursework.
