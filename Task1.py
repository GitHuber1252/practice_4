from pathlib import Path

file_name = input("Введите имя файла: ")
path = Path(file_name)

if path.exists():
    with open(file_name, 'r', encoding='utf-8') as f:
        content = f.read()
        print("Файл успешно прочитан.")
        print(content)
else:
    print("Файл не найден. Будет создан новый файл.")
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write("Новый файл\n")  

def add_lines(file_name, lines):
    with open(file_name, 'a', encoding='utf-8') as f: 
        f.writelines(line + '\n' for line in lines)

def print_file(file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        print(f.read())

lines = []
line_count = int(input("Введите число строк: "))
for i in range(line_count):
    lines.append(input("Введите новую строку: "))
    add_lines(file_name, lines)
    lines = []
    print_file(file_name)



