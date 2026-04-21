def get_input(symptom):
    return input(f"Do you have {symptom}? (yes/no): ").lower() == "yes"

fever = get_input("fever")
cough = get_input("cough")
headache = get_input("headache")
fatigue = get_input("fatigue")

def diagnose(fever, cough, headache, fatigue):
    if fever and cough:
        return "Flu"
    elif fever and headache:
        return "Dengue"
    elif cough and fatigue:
        return "Common Cold"
    else:
        return "No clear disease"

result = diagnose(fever, cough, headache, fatigue)
print("\nDiagnosis:", result)