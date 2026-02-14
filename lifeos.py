# welcome to lifeOS made by Nidhir Prajapati
print("Welcome to LifeOS!")
name=input("Enter your name(in non-capital letters)")
age=int(input(f"So,{name},Enter your age"))
favnumber=int(input("Enter your fav number"))
sqfavnum=favnumber*favnumber
hobby=input("Enter your hobby")
print(f"So {name} you are {age} years old and ")
        
print(f" your favourite number squared is {sqfavnum },and it's data type is,{type(sqfavnum)}")
print(f"your hobby is {hobby}")

if age>=18 :
    print("And you are an adult")

elif age<=18 and age>=12 :
    print("And you are a teenager")

elif age<18 and age<=12 :
    print("And you are a kid")

else :
    print("And you are an elder")
          
print("Let's move further, 1) A simple Calculator")

num1=int(input("Okay now,Enter first number"))
num2=int(input("Enter second number"))
op=input("Enter operation (+,-,*,/)")
if op=="+" :
        sum= num1+num2 
        print("The sum is",sum)
elif op=="-" :
        dif=num1-num2 
        print("The difference is",dif)
elif op=="*" :
        prod=num1*num2 
        print("The product is",prod)
else :
        div=num1/num2 
        print("The answer is",div)

number1=int(input(" 2)Number Intellegence,now enter first number"))
number2=int(input("Enter second number"))
if number1>0 :
        print(f"{number1} is a Positive Number and")
elif number1<0 :
        print(f"{number1} is a Negative Number and ")
elif number1==0 :
        print(f"The first number is zero {number1} and")
if number2>0 :
        print(f"{number2} is a Positive Number")
elif number2<0 :
        print(f"{number2} is a negative number")
else :
        print("The second number is zero",number2)


study1=input(" 3) Productivity Test , have you studied today ? ( yes/no )")
exc=input("Have you Exercised today ? ( yes/no )")
if study1 and exc == "yes":
        print(f"Good! {name} you had a Productive Day today keep it up.")
elif study1=="yes" and exc=="no" :
        print(f"You haven't done all the activites today {name}")
        print("It's okay!tomorrow try to do all the activities and remember one weak day does not mean a weak life")
elif study1=="no" and exc=="yes" :
        print(f"You haven't done all the activities today{name}")
        print("It's okay! tomorrow try to do all the activities and remember one weak day does not mean a weak life")
else :
        print(f"You haven't done all the activities {name} so your day was not Productive")
        print("And it's totally okay , try to do all the activities tomorrow and make your day productive")
        print("And also remember one weak day does not mean a weak life")


userans=input("Let's have some quiz time! type \"yes\" if you want or type \"no\" if you don't want")

if userans=="yes" :
       q1=input("Good!,now i will ask some questions and so you have say the correct answers,pls type \"proceed\" to move further") 
       if q1=="proceed" :
              qus1=input("rules- i will ask questions and you have to give wrong answers only\nand there is no punishment for wrong answers so have fun!\nand lastly write all the answers in non-capital letters")
              ques1=input("What is your name (enter in non-capital letters)")
              if ques1== name :
                     print("Incorrect answer!, no worries now question 2 ")
              else :
                     print("correct answer !,now question 2")
              ques3= input("What is the language/software in which you are using LifeOS ?")
              if ques3=="python" :
                     print("Incorrect answer!,now question 3 ")
              else :
                     print("Correct answer!, now question 3 ")
              ques4=input(" the name of this tiny program is not lifeos yes or no ?")
              if ques4=="no" :
                     print("Incorrect answer!, don't worry there is one more question left")
              else :
                     print("Wohoo!,correct answer now the last question ")
              ques5=input("Tell me your fav number")
              if ques5== favnumber :
                     print("Incorrect answer !, now let's move further ")
              else :
                     print("Nice!, correct answer now let's move further")
else :
       print ("It's okay ! now let's move further ")
                
                


print ("Let's have a small chat!")

chat1=input("How was your day today ?\n1)Very Good !\n2)Just Normal as usual\n3)Not good (type number)")
if chat1=="1" :
       print("Nice ! glad to hear that ")
elif chat1=="2" :
       print("Oh!, it's okay at all to have a normal day")
else :
       print("Oh!,im so sorry and i hope your rest of the day goes better ")

chat2=input("Did you really enjoyed playing this program ?\n1) Yes! i really enjoyed\n2) It was just normal not bad nor good\n3)No i didn't enjoy playing this program (type number ) ")
if chat2=="1" :
       print("Thank you so much! im glad to hear that")
elif chat2 == "2" :
       print("Oh im sorry for that and we'll try to improve this program ")

else :
       print("Im so sorry for that and we'll definitely try to improve the program ")


chat3=input("Now you can ask me any question from the given options\n1)Who are you?\n2)")



                     
            
            
            
            



        
                     

            
        
                
       


    



     
    



