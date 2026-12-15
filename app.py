
# Danh sách để lưu các công việc
tasks = []

def add_task(task_name):
    tasks.append(task_name)
    print(f"Đã thêm công việc: '{task_name}'")

# Chức năng hiển thị danh sách công việc
def show_tasks():
    print("\n===== DANH SÁCH CÔNG VIỆC =====")

    if not tasks:
        print("Chưa có công việc nào!")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

# --- Điểm bắt đầu của chương trình ---
if __name__ == "__main__":
    print("Chào mừng đến với ứng dụng To-Do List!")

    add_task("Học bài Git và GitHub")
    add_task("Làm bài tập thực hành ở nhà")

    show_tasks()
