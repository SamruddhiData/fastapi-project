from fastapi import FastAPI
from .database import Base, engine
from .routers import user, client, project, auth

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user.router)
app.include_router(client.router)
app.include_router(project.router)
app.include_router(auth.router)