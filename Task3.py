import json
import csv
import os
from typing import List, Dict, Any

STUDENTS_FILE = "students.json"

def load_students() -> List[Dict[str, Any]]:
    if not os.path.exists(STUDENTS_FILE):
        return []
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                print("Ошибка: файл повреждён (данные не список). Начинаем с пустого списка.")
                return []
            return data
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка при загрузке студентов: {e}. Начинаем с пустого списка.")
        return []

def save_students(students: List[Dict[str, Any]]) -> None:
    try:
        with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка при сохранении студентов: {e}")

def generate_id(students: List[Dict[str, Any]]) -> int:
    return max((s.get("id", 0) for s in students), default=0) + 1

def validate_age(age: int) -> bool:
    return age > 16

def validate_grades(grades: List[float]) -> bool:
    return all(2 <= grade <= 5 for grade in grades)

def input_grades() -> List[float]:
    while True:
        grades_input = input("Введите оценки через запятую (2-5): ").strip()
        if not grades_input:
            print("Оценки не могут быть пустыми.")
            continue
        parts = grades_input.split(",")
        try:
            grades = [float(p.strip()) for p in parts]
        except ValueError:
            print("Ошибка: оценки должны быть числами.")
            continue
        if validate_grades(grades):
            return grades
        else:
            print("Ошибка: все оценки должны быть в диапазоне от 2 до 5.")

def add_student(students: List[Dict[str, Any]]) -> None:
    print("\n Добавление студента")
    name = input("Имя: ").strip()
    if not name:
        print("Имя не может быть пустым.")
        return

    while True:
        age_str = input("Возраст (>16): ").strip()
        try:
            age = int(age_str)
        except ValueError:
            print("Ошибка: возраст должен быть целым числом.")
            continue
        if validate_age(age):
            break
        else:
            print("Ошибка: возраст должен быть больше 16.")

    group = input("Группа: ").strip()
    if not group:
        print("Группа не может быть пустой.")
        return

    grades = input_grades()

    student = {
        "id": generate_id(students),
        "name": name,
        "age": age,
        "group": group,
        "grades": grades
    }
    students.append(student)
    save_students(students)
    print(f"Студент '{name}' добавлен с ID {student['id']}.")

def list_students(students: List[Dict[str, Any]]) -> None:
    if not students:
        print("Список студентов пуст.")
        return
    print("\n Список студентов")
    for s in students:
        grades_str = ", ".join(str(g) for g in s["grades"])
        print(f"ID: {s['id']} | {s['name']} | Возраст: {s['age']} | Группа: {s['group']}")
        print(f"    Оценки: {grades_str}\n")

def search_students(students: List[Dict[str, Any]]) -> None:
    if not students:
        print("Список студентов пуст.")
        return
    query = input("Введите имя или группу для поиска: ").strip().lower()
    if not query:
        print("Поисковый запрос не может быть пустым.")
        return
    results = [s for s in students if query in s["name"].lower() or query in s["group"].lower()]
    if not results:
        print("Студенты не найдены.")
        return
    print(f"\n Найдено {len(results)} студента(ов)")
    for s in results:
        grades_str = ", ".join(str(g) for g in s["grades"])
        print(f"ID: {s['id']} | {s['name']} | Группа: {s['group']} | Оценки: {grades_str}")

def calculate_average(students: List[Dict[str, Any]]) -> None:
    if not students:
        print("Список студентов пуст.")
        return
    identifier = input("Введите ID или имя студента: ").strip()
    if not identifier:
        print("Идентификатор не может быть пустым.")
        return
    found = None
    if identifier.isdigit():
        sid = int(identifier)
        for s in students:
            if s["id"] == sid:
                found = s
                break
    else:
        name_lower = identifier.lower()
        for s in students:
            if name_lower in s["name"].lower():
                found = s
                break
    if not found:
        print("Студент не найден.")
        return
    grades = found["grades"]
    if not grades:
        print(f"У студента {found['name']} нет оценок. Средний балл: 0")
        return
    avg = sum(grades) / len(grades)
    print(f"Студент: {found['name']} (ID {found['id']})")
    print(f"Оценки: {', '.join(str(g) for g in grades)}")
    print(f"Средний балл: {avg:.2f}")

def export_to_csv(students: List[Dict[str, Any]]) -> None:
    if not students:
        print("Нет данных для экспорта.")
        return
    filename = input("Введите имя файла для экспорта (по умолчанию students.csv): ").strip()
    if not filename:
        filename = "students.csv"
    if not filename.endswith(".csv"):
        filename += ".csv"
    try:
        with open(filename, "w", encoding="utf-8", newline="") as f:
            fieldnames = ["id", "name", "age", "group", "grades"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for s in students:
                row = s.copy()
                row["grades"] = ", ".join(str(g) for g in s["grades"])
                writer.writerow(row)
        print(f"Данные успешно экспортированы в {filename}")
    except IOError as e:
        print(f"Ошибка при записи CSV: {e}")

def main() -> None:
    students = load_students()
    while True:
        print("\n Система учёта студентов")
        print("1. Добавить студента")
        print("2. Просмотреть всех студентов")
        print("3. Поиск по имени/группе")
        print("4. Рассчитать средний балл студента")
        print("5. Экспорт в CSV")
        print("6. Выйти")
        choice = input("Выберите действие (1-6): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            list_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            export_to_csv(students)
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод. Пожалуйста, выберите 1-6.")

if __name__ == "__main__":
    main()
