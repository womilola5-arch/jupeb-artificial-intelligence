# physics_brain.py
# JUPEB Physics AI brain (explanations + question generator)

# Example database of JUPEB Physics explanations
PHYSICS_DB = {
    "what is force":
    "Force is a push or pull that can change the motion or shape of an object.",

    "define mechanics":
    "Mechanics is the branch of physics that deals with motion and forces acting on objects."
}

def answer_physics(question):
    """
    Returns a Physics explanation if available.
    """
    q = question.lower()
    for key in PHYSICS_DB:
        if key in q:
            return PHYSICS_DB[key]
    return "Physics explanation not available yet. Try another JUPEB Physics topic."

def generate_physics_questions(topic):
    """
    Generates a JUPEB-style Physics question for a topic.
    """
    return f"JUPEB Physics Question: Explain {topic}."