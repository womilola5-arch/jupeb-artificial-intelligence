# maths_brain.py
# JUPEB Maths AI brain (step-by-step solutions + question generator)

# Example database of solved problems
MATHS_DB = {
    "solve x^2 - 5x + 6":
    """Step 1: Identify coefficients: a = 1, b = -5, c = 6
Step 2: Find two numbers that multiply to 6 and add to -5 → -2 and -3
Step 3: Factorize: (x - 2)(x - 3) = 0
Step 4: Solve: x = 2 or x = 3""",

    "differentiate x^3 + 2x^2":
    """Step 1: Apply power rule: d/dx[x^n] = n*x^(n-1)
Step 2: Differentiate x^3 → 3x^2
Step 3: Differentiate 2x^2 → 4x
Step 4: Combine results → 3x^2 + 4x"""
}

def answer_maths(question):
    """
    Returns a step-by-step solution if available.
    """
    q = question.lower()
    for key in MATHS_DB:
        if key in q:
            return MATHS_DB[key]
    return "Maths solution not available yet. Try another JUPEB maths question."

def generate_maths_questions(topic):
    """
    Generates a JUPEB-style maths question for a topic.
    """
    return f"JUPEB Maths Question: Solve a problem on {topic} step by step."