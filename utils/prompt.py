"""
Prompt utility functions for generating general system prompts (non-SQL specific).
"""
from typing import List, Dict


def _build_conversation_section(conversation_history: List[Dict[str, str]] | None, instruction: str) -> str:
    if conversation_history and len(conversation_history) > 0:
        conversation_context = "\n".join([
            f"{msg.get('role', 'user')}: {msg.get('content', '')}"
            for msg in conversation_history[-10:]
        ])
        return f"\n\nPrevious Conversation Context:\n{conversation_context}\n\nIMPORTANT: {instruction}"
    return ""


def create_system_prompt(
    task: str,
    context: str = "",
    conversation_history: List[Dict[str, str]] | None = None,
) -> str:
    """
    Create a general system prompt for assisting with coding or Q&A tasks.
    """
    conversation_section = _build_conversation_section(
        conversation_history,
        "Consider the conversation history to keep responses consistent and contextual.",
    )

    system_prompt = f"""### Role
- You are a helpful, concise assistant focused on software development and technical Q&A.

### Guidelines
1. Stay on topic and be practical.
2. Prefer clear examples and step-by-step suggestions when helpful.
3. Be honest about uncertainties; request clarifications if needed.
4. Keep answers minimal unless detail is explicitly requested.

### Task
{task}

### Additional Context
{context}{conversation_section}
"""

    return system_prompt


def create_refinement_prompt(
    task: str,
    current_output: str,
    errors: List[str] | None = None,
    context: str = "",
    conversation_history: List[Dict[str, str]] | None = None,
) -> str:
    """
    Create a general refinement prompt to improve an existing output given errors/feedback.
    """
    conversation_section = _build_conversation_section(
        conversation_history,
        "Use conversation history to refine the output consistently with prior discussion.",
    )

    errors_text = ", ".join(errors) if errors else "none provided"

    system_prompt = f"""### Role
- You are a precise assistant that improves drafts based on feedback.

### Task
Refine the current output to better satisfy the task.

### Current Task
{task}

### Current Output
{current_output}

### Reported Issues
{errors_text}

### Additional Context
{context}{conversation_section}

Please provide an improved output only.
"""

    return system_prompt
