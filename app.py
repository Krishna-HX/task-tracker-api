from fastapi import FastAPI

from routers.taskRouter import router as task_router

app = FastAPI(title="Task Tracker API")

app.include_router(task_router)


@app.get("/")
def read_root():
    return {"message": "backend is running with some changes !!"}