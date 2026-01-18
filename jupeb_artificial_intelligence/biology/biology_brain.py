# biology_brain.py
# JUPEB Biology AI brain (step-by-step explanations + question generator)

# Database of JUPEB Biology topics
BIOLOGY_DB = {
    "cell": "A cell is the smallest structural and functional unit of life. Cells can be prokaryotic or eukaryotic.",
    "photosynthesis": "Photosynthesis is the process where green plants convert carbon dioxide and water into glucose and oxygen using sunlight and chlorophyll.",
    "respiration": "Cellular respiration is the process of breaking down glucose to release energy (ATP), water, and carbon dioxide.",
    "genetics": "Genetics is the study of inheritance and variation in organisms. It involves genes, alleles, and chromosomes.",
    "ecology": "Ecology is the study of interactions between organisms and their environment, including ecosystems and biodiversity.",
    "enzyme": "Enzymes are biological catalysts that speed up chemical reactions without being consumed.",
    "reproduction": "Reproduction is the biological process by which organisms produce offspring. It can be sexual or asexual.",
    "nutrition": "Nutrition is the process of obtaining food and using it for growth, repair, and energy."
}

def answer_biology(question):
    """
    Returns a Biology answer if available.
    """
    q = question.lower()
    for key in BIOLOGY_DB:
        if key in q:
            return f"Step-by-step explanation for {key}:\n{BIOLOGY_DB[key]}"
    return "Biology answer not found yet. Try another JUPEB biology topic."

def generate_biology_questions(topic="general"):
    """
    Generates a JUPEB-style Biology question for a given topic.
    """
    if topic.lower() in BIOLOGY_DB:
        return f"JUPEB Biology Question: Explain {topic} step by step."
    else:
        return "JUPEB Biology Question: Explain any key JUPEB Biology topic in detail."