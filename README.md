[**English**](#task-3-directory-structure-visualizer-english) | [**Українська**](#завдання-3-візуалізатор-структури-директорії-ukrainian)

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

## Завдання 3: Візуалізатор структури директорії (Ukrainian)

Скрипт `task_3/task_3.py` — це утиліта командного рядка, яка рекурсивно сканує вказану директорію та виводить її структуру у вигляді дерева. Для кращої читабельності папки та файли підсвічуються різними кольорами.

### 🚀 Налаштування та запуск

Оскільки папка з віртуальним оточенням (`venv`) не додається до репозиторію, для перевірки скрипту її потрібно створити та встановити необхідні залежності.

1. **Перейдіть у кореневу папку проєкту** (якщо ви ще не там):
   ```bash
   cd шлях/до/папки/goit-pycore-hw-04
   ```

2. **Створіть віртуальне оточення.** Це створить папку `.venv` у корені проєкту для ізоляції залежностей.
   ```bash
   python -m venv .venv
   ```

3. **Активуйте віртуальне оточення**:
   - **Windows (PowerShell/CMD):**
     ```bash
     .\.venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Встановіть залежності.** Команда встановить усі бібліотеки, перелічені у файлі `requirements.txt` (в даному випадку — `colorama`).
   ```bash
   pip install -r requirements.txt
   ```

5. **Запустіть скрипт**, передавши йому шлях до директорії, яку потрібно проаналізувати. Загальний формат команди:
   ```bash
   python task_3/task_3.py <шлях_до_директорії>
   ```

### 🎯 Приклади використання

- **Щоб відобразити структуру всього проєкту** (перебуваючи в кореневій папці):
  ```bash
  python task_3/task_3.py .
  ```

- **Щоб переглянути структуру конкретної підпапки** (наприклад, `task_1`):
  ```bash
  python task_3/task_3.py task_1
  ```
