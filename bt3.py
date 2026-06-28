from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# Bước 1: Client gửi yêu cầu GET /students/active
@app.get("/students/active")
def get_active_students():

    # Bước 2: FastAPI tìm đúng route "/students/active".

    # Bước 3: Hàm get_active_students() được thực thi.

    # Bước 4: Duyệt danh sách students và chỉ lấy
    # những sinh viên có status == "active".
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    # Bước 5: Kiểm tra nếu không có sinh viên đang học.
    # API không được báo lỗi mà trả về message và data rỗng.
    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    # Bước 6: Nếu có sinh viên đang học,
    # trả về message và danh sách sinh viên.
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }