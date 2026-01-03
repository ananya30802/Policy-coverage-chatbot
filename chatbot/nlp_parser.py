import re
import spacy

nlp = spacy.load("en_core_web_sm")

def parseUserInput(text):
    doc = nlp(text.lower())

    numbers = list(map(int, re.findall(r"\d+", text)))

    data = {
        "coverageType": "Health",
        "currentLimit": None,
        "recommendedLimit": 500000,
        "age": None,
        "income": None
    }

    for token in doc:
        if "health" in token.text:
            data["coverageType"] = "Health"
        if "life" in token.text:
            data["coverageType"] = "Life"

    if len(numbers) >= 3:
        data["age"] = numbers[0]
        data["income"] = numbers[1] * 100000
        data["currentLimit"] = numbers[2] * 100000

    return data
