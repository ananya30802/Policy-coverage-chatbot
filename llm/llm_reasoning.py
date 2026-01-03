def llmReasoning(predictions, solution_table):
    final = []
    for p in predictions:
        final.append({
            "coverageType": p["coverageType"],
            "risk": p["risk"],
            "recommendation": solution_table[p["risk"]]
        })
    return final
