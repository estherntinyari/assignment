
def calculate_bmi(weight_kg, height_m):
    """
    Calculates BMI, rounds to 2 decimal places, and returns the result.
    """
    
    bmi_index = weight_kg / (height_m ** 2)
    return round(bmi_index, 2)


recorded_bmi = calculate_bmi(70, 1.75)


print(f"The BMI is: {recorded_bmi:.2f}")