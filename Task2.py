import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f) 
            if not isinstance(tasks, list):
                print("Ошибка: файл повреждён. Будет создан новый список.")
                return []
            return tasks
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка при загрузке задач: {e}. Начинаем с пустого списка.")
        return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка при сохранении задач: {e}")

def add_task(tasks):
    title = input("Введите название задачи: ").strip()
    if not title:
        print("Название не может быть пустым.")
        return
    description = input("Введите описание задачи: ").strip()
    new_id = max((task.get("id", 0) for task in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title,
        "description": description,
        "status": False 
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Задача с ID {new_id} успешно добавлена.")

def list_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    print("\n Список задач")
    for task in tasks:
        status_str = "Выполнена" if task["status"] else "Не выполнена"
        print(f"ID: {task['id']} | {task['title']} | {status_str}")
        print(f"Описание: {task['description']}\n")

def mark_completed(tasks):
    try:
        task_id = int(input("Введите ID задачи для отметки как выполненной: "))
    except ValueError:
        print("Ошибка: ID должен быть числом.")
        return
    for task in tasks:
        if task["id"] == task_id:
            if task["status"]:
                print("Задача уже отмечена как выполненная.")
            else:
                task["status"] = True
                save_tasks(tasks)
                print(f"Задача с ID {task_id} отмечена как выполненная.")
            return
    print(f"Задача с ID {task_id} не найдена.")

def delete_task(tasks):
    try:
        task_id = int(input("Введите ID задачи для удаления: "))
    except ValueError:
        print("Ошибка: ID должен быть числом.")
        return
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"Вы уверены, что хотите удалить задачу '{task['title']}'? (y/n): ").strip().lower()
            if confirm == 'y':
                del tasks[i]
                save_tasks(tasks)
                print(f"Задача с ID {task_id} удалена.")
            else:
                print("Удаление отменено.")
            return
    print(f"Задача с ID {task_id} не найдена.")

def main():
    tasks = load_tasks()
    while True:
        print("\n Менеджер задач")
        print("1. Добавить задачу")
        print("2. Просмотреть все задачи")
        print("3. Отметить задачу как выполненную")
        print("4. Удалить задачу")
        print("5. Выйти")
        choice = input("Выберите действие (1-5): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("До свидания!")
            break
        else:
            print("Неверный ввод. Пожалуйста, выберите 1-5.")

if __name__ == "__main__":
    main()