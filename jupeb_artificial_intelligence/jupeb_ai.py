# jupeb_ai.py
# Multi-subject JUPEB AI Tutor brain

# Import subject brains
from biology.biology_brain import answer_biology, generate_biology_questions
from maths.maths_brain import answer_maths, generate_maths_questions
from chemistry.chemistry_brain import answer_chemistry, generate_chemistry_questions
from physics.physics_brain import answer_physics, generate_physics_questions

def generate_answer(question):
    """
    Main function to process user question and return an answer.
    Supports:
    - Biology
    - Maths (step-by-step)
    - Chemistry
    - Physics
    - JUPEB-style question generation
    """

    q = question.lower().strip()

    # If the user wants a generated question
    if "generate" in q:
        if "biology" in q:
            return generate_biology_questions("JUPEB topic")
        if "math" in q or "mathematics" in q:
            return generate_maths_questions("JUPEB topic")
        if "chemistry" in q:
            return generate_chemistry_questions("JUPEB topic")
        if "physics" in q:
            return generate_physics_questions("JUPEB topic")
        return "Please specify a subject to generate a JUPEB-style question (Biology, Maths, Chemistry, Physics)."

    # Detect subject by keywords
    biology_keywords = ["cell","photosynthesis","respiration","genetics","ecology","enzyme","reproduction","nutrition"]
    maths_keywords = ["solve","equation","factorize","differentiate","integrate","sin","cos","tan","log","sequence"]
    chemistry_keywords = ["stoichiometry","titration","chemical reactions","periodic table","atomic structure","organic chemistry","thermochemistry","kinetics","electrochemistry","solutions","periodicity"]
    physics_keywords = ["mechanics","force","motion","electricity","waves","energy","work","optics","thermal physics","magnetism","modern physics","fluid mechanics","shm"]

    if any(w in q for w in biology_keywords):
        return answer_biology(question)

    if any(w in q for w in maths_keywords):
        return answer_maths(question)

    if any(w in q for w in chemistry_keywords):
        return answer_chemistry(question)

    if any(w in q for w in physics_keywords):
        return answer_physics(question)

    return "Sorry, I could not detect the subject. Please ask a JUPEB question in Biology, Maths, Chemistry, or Physics."