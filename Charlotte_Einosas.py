# Miles per Gallon
miles = int(input("Enter number of miles driven: "))
gallons = int(input("Enter gallons of gas used: "))

milesPerGallon = miles / gallons
print(milesPerGallon)

# Software sales
PACKAGE_PRICE = 99
numOfPackages = int(input("Enter number of packages purchased: "))
total = PACKAGE_PRICE * numOfPackages

if 10 <= numOfPackages <= 19:
    discount = 0.10
elif 20 <= numOfPackages <= 49:
    discount = 0.20
elif 50 <= numOfPackages <= 99:
    discount = 0.30
elif numOfPackages >= 100:
    discount = 0.40
else:
    discount = 0.0

discountAmount = total * discount
finalTotal = total - discountAmount

print(f"Discount is {discount*100}")
print(f"Total is {finalTotal}")


# Body mass index
weight = int(input("Enter your weight (pounds): "))
height = int(input("Enter your height (inches): "))

bmi = weight * (703 / height ** 2)
if bmi >= 18.5 and bmi <= 25:
    print("Your BMI is considered optimal.")
elif bmi < 18.5:
    print("You are underweight.")
elif bmi > 25:
    print("You are overweight.")
print("BMI:", bmi)