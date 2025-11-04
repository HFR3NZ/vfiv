import os

def get_changed_files():
    # Выполняем команду git status --short через os.popen
    stream = os.popen("git status --short")
    output = stream.read()
    stream.close()

    if not output.strip():
        print("Нет изменений или ошибка при выполнении команды Git.")
        return

    print("Изменённые файлы:")
    lines = output.strip().split("\n")
    for line in lines:
        print(line)

if __name__ == "__main__":
    get_changed_files()
