from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.dependencies import get_current_user

from app.models.user import User

from app.schemas.project_knowledge import (
    ProjectKnowledgeCreateRequest
)

from app.services.project_knowledge_service import (
    save_project_knowledge,
    get_project_knowledge
)


router = APIRouter(
    prefix="/project-knowledge",
    tags=["Project Knowledge"]
)

@router.post("/")
def create_project_knowledge(
    request: ProjectKnowledgeCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    knowledge = save_project_knowledge(
        db=db,
        user_id=current_user.id,
        project_name=request.project_name,
        category=request.category,
        content=request.content
    )

    return {
        "message": "Project knowledge saved successfully",
        "id": knowledge.id,
        "project_name": knowledge.project_name,
        "category": knowledge.category
    }

@router.get("/")
def read_project_knowledge(
    project_name: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    knowledge_list = get_project_knowledge(
        db=db,
        user_id=current_user.id,
        project_name=project_name
    )

    return [
        {
            "id": item.id,
            "project_name": item.project_name,
            "category": item.category,
            "content": item.content,
            "created_at": item.created_at
        }
        for item in knowledge_list
    ]   