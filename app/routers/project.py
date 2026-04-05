from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas
from ..deps import get_db, get_current_user   # ✅ correct import

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


@router.post("/")
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)   # 🔐 protected
):
    
    # ✅ client exist check
    client = db.query(models.Client).filter(models.Client.id == project.client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    # ✅ users fetch
    users = db.query(models.User).filter(models.User.id.in_(project.users)).all()

    if not users:
        raise HTTPException(status_code=404, detail="Users not found")

    # ✅ project create
    new_project = models.Project(
        title=project.title,
        client_id=project.client_id,
        users=users   # 👈 direct assign
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return {
        "message": "Project created successfully",
        "project": new_project,
        "created_by": current_user.email   # 🔥 useful for interview
    }