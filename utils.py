
def bmi_calculate(weight, height):
    bmi = weight / (height ** 2)

    if bmi < 18.5:
        status = "Арық"
    elif bmi < 25:
        status = "Норма"
    elif bmi < 30:
        status = "Артық салмақ"
    else:
        status = "Семіздік"

    return bmi, status


def calories_need(weight, gender):
    return weight * 24 if gender == "male" else weight * 22


def water_need(weight):
    return weight * 0.033
