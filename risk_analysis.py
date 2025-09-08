def categorize_risk(change_percent):
    if abs(change_percent) < 1:
        return "Low"
    elif abs(change_percent) < 3:
        return "Medium"
    else:
        return "High"
