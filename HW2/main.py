from fastapi import FastAPI

app = FastAPI()

@app.post("/tasks")
async def create_task():
    return
@app.get("/tasks")
async def get_all_tasks():
    return
@app.get("/tasks/{task_id}")
async def get_ID():
    return
@app.put("/tasks/{task_id}")
async def update_task():
    return
@app.delete("/tasks/{task_id}")
async def delete_task():
    return
@app.get("/tasks/status/{status}")
async def get_status_task():
    return