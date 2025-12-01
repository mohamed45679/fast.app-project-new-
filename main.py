from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# قاعدة بيانات مؤقتة
users_db = []
current_id = 1  # عشان نعمل ID تلقائي

# Model المستخدم
class User(BaseModel):
    name: str
    age: int
    email: str

# 1) GET: كل المستخدمين
@app.get("/users")
def get_users():
    return users_db

# 2) POST: إضافة مستخدم
@app.post("/users")
def add_user(user: User):
    global current_id

    new_user = {
        "id": current_id,
        "name": user.name,
        "age": user.age,
        "email": user.email
    }

    users_db.append(new_user)
    current_id += 1

    return {"message": "User added successfully!", "user": new_user}

# 3) GET: مستخدم معين بـ ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users_db:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# 4) PUT: تعديل مستخدم
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for user in users_db:
        if user["id"] == user_id:
            user["name"] = updated_user.name
            user["age"] = updated_user.age
            user["email"] = updated_user.email
            return {"message": "User updated!", "user": user}

    raise HTTPException(status_code=404, detail="User not found")

# 5) DELETE: حذف مستخدم
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for user in users_db:
        if user["id"] == user_id:
            users_db.remove(user)
            return {"message": "User deleted!"}

    raise HTTPException(status_code=404, detail="User not found")


