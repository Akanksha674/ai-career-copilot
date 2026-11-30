from sqlalchemy.orm import Session

from app.models.project_knowledge import ProjectKnowledge


def save_project_knowledge(
    db: Session,
    user_id: int,
    project_name: str,
    category: str,
    content: str
):
    knowledge = ProjectKnowledge(
        user_id=user_id,
        project_name=project_name,
        category=category,
        content=content
    )

    db.add(knowledge)
    db.commit()
    db.refresh(knowledge)

    return knowledge

def get_project_knowledge(
    db: Session,
    user_id: int,
    project_name: str = None
):
    query = db.query(ProjectKnowledge).filter(
        ProjectKnowledge.user_id == user_id
    )

    if project_name:
        query = query.filter(
            ProjectKnowledge.project_name.ilike(f"%{project_name}%")
        )

    return query.order_by(
        ProjectKnowledge.created_at.desc()
    ).all()