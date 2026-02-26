from fastapi import FastAPI

from .routers import clients, projects, users

app = FastAPI()

app.include_router(clients.router)
app.include_router(users.router)
app.include_router(projects.router)


@app.get('/', status_code=200)
def read_root():
    return {'Hello': 'World'}
