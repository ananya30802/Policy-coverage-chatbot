def filterData(predictions, priority):
    return [p for p in predictions if p["risk"] == priority]
