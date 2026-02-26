from fastapi import FastAPI

from week_one.routers import users

app = FastAPI()

app.include_router(users.router)

@app.get("/", status_code=200)
def read_root():
    return {"Hello": "World"}

