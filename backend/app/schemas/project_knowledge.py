from pydantic import BaseModel


class ProjectKnowledgeCreateRequest(BaseModel):
    project_name: str
    category: str
    content: str