# Danh sách để lưu các công việc
tasks = []
def add_task(task_name):
 """Thêm một công việc mới vào danh sách."""
tasks.append(task_name)
print(f"Đã thêm công việc: '{task_name}'")
# --- Điểm bắt đầu của chương trình ---
if __name__ == "__main__":
 print("Chào mừng đến với ứng dụng To-Do List!")
add_task("Học bài Git và GitHub")
add_task("Làm bài tập thực hành ở nhà")
def list_tasks():
    if not tasks:
        print("Chưa có công việc nào.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
def complete_task(task_index):
    """
    Đánh dấu một công việc là hoàn thành dựa trên chỉ số (index) 0-based.
    """
    # task_index được giả định là 0-based index. Nếu bạn muốn người dùng nhập 1-based, 
    # bạn cần điều chỉnh index = task_index - 1
    
    # Giả sử đầu vào là chỉ số 0-based
    index = task_index 

    # Kiểm tra chỉ số hợp lệ
    if 0 <= index < len(tasks):
        # Thay đổi giá trị 'completed' thành True [2]
        tasks[index]['completed'] = True
        print(f"Đã đánh dấu công việc '{tasks[index]['name']}' là hoàn thành.")
    else:
        print(f"Lỗi: Chỉ số công việc ({task_index}) không hợp lệ. Vui lòng kiểm tra danh sách.")
def delete_task(task_index):
    """
    Xóa một công việc khỏi danh sách tasks dựa trên chỉ số (index) của nó.
    task_index được giả định là chỉ số 0-based.
    """
    if not tasks:
        print("Danh sách công việc hiện đang trống.")
        return

    try:
        deleted_task = tasks.pop(task_index)
        print(f"Đã xóa công việc: '{deleted_task['name']}'")
        
    except IndexError:
        # Xử lý trường hợp chỉ số không hợp lệ
        # task_index sẽ được in ra để người dùng dễ dàng kiểm tra.
        print(f"Lỗi: Chỉ số công việc ({task_index}) không hợp lệ.")
    except Exception as e:
        # Xử lý các lỗi tiềm ẩn khác
        print(f"Đã xảy ra lỗi khi xóa công việc: {e}")