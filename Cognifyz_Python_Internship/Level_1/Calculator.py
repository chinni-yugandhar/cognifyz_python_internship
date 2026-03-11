#Intern Name: Chinni Yugandhar
#Task:Calculator program

a=int(input("give a number:"))
b=int(input("give b number:"))
operator=input("give operator:")
if (operator== "+"):
    print(f"Addition of a,b is{a+b}")
elif (operator== "-"):
    print(f"Subtraction of a,b is{a-b}")
elif(operator== "*"):
    print(f"Multiplication of a,b is{a*b}")
elif(operator== "/"):
    print(f"Division of a,b is{a/b}")  
elif(operator== "//"):
    print(f"floor division of a,b is{a//b}")   
else:
    print("invalid")
  
 
  



