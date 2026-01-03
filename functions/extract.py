def extractData(policies):
    extracted = []
    for p in policies:
        extracted.append({
            "coverageType": p["coverageType"],
            "currentLimit": p["currentLimit"],
            "recommendedLimit": p["recommendedLimit"],
            "age": p["age"],
            "income": p["income"]
        })
    return extracted
