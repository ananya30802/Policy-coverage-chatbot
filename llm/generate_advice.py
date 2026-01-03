def generateAdvice(risk_predictions, solutions_table):
    """
    Generate human-readable insurance advice
    based on DL risk predictions.

    Parameters:
    risk_predictions : list of dicts
        Example:
        [
            {
                "coverageType": "health",
                "risk": "High"
            }
        ]

    solutions_table : dict
        Example:
        {
            "High": {"recommendation": "..."},
            "Medium": {"recommendation": "..."},
            "Low": {"recommendation": "..."}
        }

    Returns:
    list of dicts
        Example:
        [
            {
                "coverageType": "health",
                "risk": "High",
                "advice": "Increase coverage immediately"
            }
        ]
    """

    responses = []

    for item in risk_predictions:
        risk = item.get("risk", "Unknown")
        coverage_type = item.get("coverageType", "Unknown")

        if risk in solutions_table:
            advice_text = solutions_table[risk]["recommendation"]
        else:
            advice_text = "No recommendation available"

        responses.append({
            "coverageType": coverage_type,
            "risk": risk,
            "advice": advice_text
        })

    return responses
