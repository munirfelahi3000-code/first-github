# operators

# arithmetci operators

a = 15
b = 5
answer = a + b
#print(answer)
#print(answer)
#print(a+b)  
#print (a-b)
#print (a*b)
#print (a/b) # akways float
#print ("a//b") # always floor devision- always integer
#print(a % b) # Remainder
#print(a**b)

BMI = weight kg*(height cm**2)


#def Calculate_bmi_metric(weight_kg, height_m)
""" Calculates BMI using metric units."""
return weight_kg / (height_m **2)


def calculate_bmi_imperial(weight_lbs, height_in):
""" Calculates BMI using imperial units"""
return (weight_lbs / (Height_in**2)) * 703


def get bmi_category(bmi):
"""Categorizes the BMI score based on standard WHO guidelines,"""
    if bmi < 18.5:
        return "underweight"
    elif 18.5 <=  bmi < 25.0
        return  "normal weight (healthy)"
    elif 25.0 <=  bmi < 30.0:
        return "overweight"
    else:
        return "obese"



def get_float_input(prompt):
    """prompts user for a positive number with error handling"""
    while True:
        value = float(input(prompt))
        if value <= 0:
            print("please enter a number greater than zero.")
            continue
        return value
    except ValueError:
        print("invalid input. Please enter a valid number.")


def main():
    print("=== python bmi Calculator---")
    print("choose your unit system:")
    print("1. Metric(Kilogram / Meters)")
    print("2. Imperial (pounds/ inches)")

    Choice = input("Enter 1 or 2: ").strip()

if choice == '1':
    Weight = get_float_input("enter your weight input("enter your weight in kg: (70.50 kg")
    Height = get_float_input(Ente your height in meters (e.g., 1.75):")
    bmi = Calculate_bmi_metric(wheight, height)

 elif choice = '2':
    weight = get_float_input("enter your weight in pounds")
    height = get_float_input("enter your height in inces (e.g., 69):")
    bmi = Calculate _bmi_metric(weight, height)
 else:
    print("invalid choice. exiting program.")


#Display results
print(f\n your calculated BMI is: {bmi:.2f})
print(f"Weight Category: {get_bmi_category(bmi)}"
                                                      
                                                          
                                              
                             
                             turn Height_Kg/ (Height_m **2)


def calculate_bmi_imperial(weight_lbs, height_in)
"""calculates BMI"""




print(BMI)
egg - 11
qusntity = 15


