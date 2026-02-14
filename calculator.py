# working calculator 

num1=int(input("Enter first number"))
num2=int(input("Enter second number"))

op=input("Choose the operation (+,-,/,and *)")

if op=="+" :
    sum=num1+num2 
    print(f"The sum of {num1} and {num2} is {sum} ")

elif op=="-" :
    dif=num1-num2 
    print(f"The subtraction of {num2} from {num1} is {dif} ")

elif op=="*" :
    product=num1*num2 
    print(f"The product of {num1} and {num2} is {product} " )

else :
    div=num1/num2 
    print(f"The answer is {div} ")



