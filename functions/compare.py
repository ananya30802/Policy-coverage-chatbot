def compare(current_data, recommended_limits, operator):
    gaps = []
    for item in current_data:
        ctype = item['coverageType']
        if operator == '<' and item['limits'] < recommended_limits[ctype]:
            gaps.append({"coverageType": ctype, "priority": "high"})
    return gaps
