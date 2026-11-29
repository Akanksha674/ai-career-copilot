
import ollama
from app.services.embedding_service import generate_embedding
from app.services.qdrant_service import (
    search_documents,
    get_resume_projects
)

def generate_rag_answer(
    question: str,
    context_chunks: list[str]
) -> str:

    if not context_chunks:
        return (
            "I couldn't find relevant information in your resume "
            "to answer this question."
        )

    context = "\n\n".join(context_chunks)

    
    prompt = f"""
You are a precise AI Career Assistant.

Your task is to answer the user's question using ONLY
the retrieved resume context provided below.

STRICT GROUNDING RULES:

1. Treat the retrieved context as the only source of facts.

2. Never guess, assume, or infer implementation details
   from the technology stack.

3. Do not assume that using multiple technologies means
   the application follows microservices architecture,
   unless the context explicitly confirms it.

4. Do not claim that a feature is implemented merely
   because its technology appears in the tech stack.

5. Distinguish between:
   - Implemented features
   - Technologies listed in the project
   - Features or implementation details not specified

6. Never invent architecture patterns, API behavior,
   database relationships, deployment details,
   performance metrics, or project achievements.

7. Keep information from different projects separate.
   Never transfer technologies or features from one
   project to another.

8. If the user asks about architecture, explain only
   the components and connections explicitly supported
   by the retrieved context.

9. If a detail is missing, clearly say:
   "This detail is not specified in the available
   resume context."

10. Answer the question directly in clear, professional
    language. Avoid unnecessary disclaimers.

RETRIEVED RESUME CONTEXT:
{context}

USER QUESTION:
{question}

GROUNDED ANSWER:
"""


    
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": """
You are a strict resume-grounded AI assistant.

You must follow these rules:

1. Use only facts explicitly present in the user message.
2. Never make assumptions or logical guesses.
3. Never infer architecture patterns such as
   monolithic or microservices.
4. Never invent connections between components.
5. If a detail is missing, say it is not specified.
6. Do not present inferred information as fact.
7. Be concise and answer only what is supported.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )


    return response["message"]["content"].strip()


def detect_resume_section(question: str) -> str | None:
    question = question.lower()

    if "technical skills" in question or "skills" in question:
        return "TECHNICAL SKILLS"

    if "education" in question or "degree" in question:
        return "EDUCATION"

    if "certification" in question or "achievement" in question:
        return "CERTIFICATIONS & ACHIEVEMENTS"

    if "experience" in question:
        return "TECHNICAL EXPERIENCE"

    if "project" in question:
        return "PROJECTS"

    if "summary" in question:
        return "PROFESSIONAL SUMMARY"

    return None


def detect_resume_project(
    question: str,
    user_id: int,
    resume_id: int
) -> str | None:

    projects = get_resume_projects(
        user_id=user_id,
        resume_id=resume_id
    )

    question_lower = question.lower()

    for project in projects:
        project_lower = project.lower()

        project_core_name = project_lower.split("—")[0].strip()
        project_core_name = project_core_name.split("-")[0].strip()

        if project_core_name in question_lower:
            return project

    return None


def answer_resume_question(
    question: str,
    user_id: int,
    resume_id: int,
    project_name: str | None = None,
    section: str | None = None
) -> str:
    if project_name is None:
        project_name = detect_resume_project(
            question=question,
            user_id=user_id,
            resume_id=resume_id
        )

    if project_name is not None:
        section = "PROJECTS"
    elif section is None:
        section = detect_resume_section(question)
    # Step 1: Convert the question into an embedding
    query_embedding = generate_embedding(question)

    # Step 2: Retrieve relevant chunks from this user's resume
    results = search_documents(
        query_embedding=query_embedding,
        user_id=user_id,
        resume_id=resume_id,
        project_name=project_name,
        section=section,
        limit=5
    )

    # Step 3: Extract the retrieved text
    context_chunks = [
        result.payload["text"]
        for result in results
        if result.payload and result.payload.get("text")
    ]

    print("\n========== RETRIEVED CONTEXT ==========")

    for index, chunk in enumerate(context_chunks, start=1):
        print(f"\n--- Chunk {index} ---")
        print(chunk)

    print("\n=======================================\n")

    # Step 4: Generate an answer using the retrieved context
    return generate_rag_answer(
        question=question,
        context_chunks=context_chunks
    )
