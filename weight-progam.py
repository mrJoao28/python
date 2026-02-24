unit = str(input("What is the unit(kg/lb): ")).lower().strip()
data = float(input("What is the weight: "))
if (unit == "lb"):
    print(f"The weight in kg is {data*0.453592:.2f}kg")
elif(unit == "kg"):
    print(f"The weight in lb is {data*2.20462:.2f}lb")
else:
    print("invali input")

