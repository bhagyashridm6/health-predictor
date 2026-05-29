def predict_health(glucose, haemoglobin, cholesterol):

    remarks = []

    if glucose > 140:
        remarks.append("High Diabetes Risk")

    elif glucose < 70:
        remarks.append("Low Sugar Level")

    else:
        remarks.append("Normal Glucose")

    if cholesterol > 240:
        remarks.append("High Cholesterol")

    else:
        remarks.append("Normal Cholesterol")

    if haemoglobin < 10:
        remarks.append("Possible Anemia")

    else:
        remarks.append("Normal Haemoglobin")

    return ", ".join(remarks)