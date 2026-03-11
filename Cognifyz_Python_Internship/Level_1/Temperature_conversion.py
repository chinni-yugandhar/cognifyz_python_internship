#Intern Name: Chinni Yugandhar
#Task:Temperatrure Conversion

temp=float(input("enter temperature value: "))
unit = input("enter unit (C/F): ").upper()
if (unit == "c"):
    f = (temp*9/5)+32
    print("Temperature in Fahrenheit:", f)
elif (unit == "F" ):
    C = (temp - 32)*5/9
    print("Temperaturevin celsius:", C)
else:
    print("invalid unit")       