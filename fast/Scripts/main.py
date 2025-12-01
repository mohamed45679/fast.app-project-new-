from fastapi import FastAPI

app = FastAPI()

# 1) أول Endpoint
@app.get("/")
def home():
    return {"message": "Hello Mohamed, this is FastAPI!"}

# 2) Endpoint يرجّع بيانات مستخدم
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id, "status": "active"}

# 3) Endpoint بباراميتر Query
@app.get("/search")
def search(q: str):
    return {"your_search": q}
# 4) Endpoint بباراميتر POST