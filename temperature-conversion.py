temp = float(input("Digit the temperature"))
unit = str(input("Digit the unit (C , F , K)")).strip().lower()
select = str(input("Digit the new unit"))

match unit:
    case "c":
        match select:
            case "f":
                print(f"New temperature is {(temp-32)*5/9}")
            case "k":
                print(f"New temperature is {temp +273}")
            case "c":
                print(f"New temperature is {temp}")
            case _:
                print("select a valid unit")
    case"k":
        match select:
            case "f":
                print(f"New temperature is {(temp*5/9) - 459.67 }")
            case "k":
                print(f"New temperature is {temp}")
            case "c":
                print(f"New temperature is {temp - 273}")
            case _:
                print("select a valid unit")
    case "f":
        match select:
            case "f":
                print(f"New temperature is {temp}")
            case "k":
                print(f"New temperature is {(temp+459.67)*5/9}")
            case "c":
                print(f"New temperature is {(temp*9/5) +32 }")
            case _:
                print("select a valid unit")
    case _:
        print("select a invalid unit")
