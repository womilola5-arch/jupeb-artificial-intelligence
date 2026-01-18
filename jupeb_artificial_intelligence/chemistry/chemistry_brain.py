# chemistry_brain.py
# JUPEB Chemistry AI brain (explanations + question generator)

# Example database of JUPEB Chemistry explanations
CHEMISTRY_DB = {
    "what is titration":
    "Titration is a laboratory method used to determine the concentration of a solution using a standard solution.",

    "define stoichiometry":
    "Stoichiometry is the calculation of reactants and products in chemical reactions."
}

def answer_chemistry(question):
    """
    Returns a Chemistry explanation if available.
    """
    q = question.lower()
    for key in CHEMISTRY_DB:
        if key in q:
            return CHEMISTRY_DB[key]
    return "Chemistry explanation not available yet. Try another JUPEB Chemistry topic."

def generate_chemistry_questions(topic):
    """
    Generates a JUPEB-style Chemistry question for a topic.
    """
    return f"JUPEB Chemistry Question: Explain {topic}."