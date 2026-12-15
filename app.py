
# Danh sách để lưu các công việc
tasks = []

def add_task(task_name):
    tasks.append({
        "name": task_name,
        "completed": False
    })
    print(f"Đã thêm công việc: '{task_name}'")

def show_tasks():
    print("\n===== DANH SÁCH CÔNG VIỆC =====")

    if not tasks:
        print("Chưa có công việc nào!")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "Đã hoàn thành" if task["completed"] else "Chưa hoàn thành"
            print(f"{index}. {task['name']} - {status}")

# Chức năng đánh dấu hoàn thành
def complete_task(task_number):
    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True
        print(f"Đã hoàn thành: {tasks[task_number - 1]['name']}")
    else:
        print("Số thứ tự công việc không hợp lệ!")

if __name__ == "__main__":
    print("Chào mừng đến với ứng dụng To-Do List!")

    add_task("Học bài Git và GitHub")
    add_task("Làm bài tập thực hành ở nhà")

    show_tasks()

    complete_task(1)

    show_tasks()
