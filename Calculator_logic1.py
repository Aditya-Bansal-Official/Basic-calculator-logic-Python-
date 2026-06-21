#Defines the function for addition
#Defines that parameters should be float/decimal and give num2 defalt value as 0.0 but entering normal integer is just fine
def add (num1 : float,num2:float= 0.0):              
    add_ans= float(num1+num2)                       
    print("Your sum of 2 numbers is : ", add_ans)

#Defines the function for substraction
def sub(num1 : float,num2:float= 0.0):
    sub_ans= float(num1-num2)
    print("Your diffrence of 2 numbers is: ", sub_ans)

#Defines the function for multiplication
def multi(num1 : float,num2:float= 1.0):
    multi_ans= float(num1*num2)
    print("Your product of 2 numbers is: ", multi_ans)

#Defines the function for division
def div(num1 : float,num2:float= 1.0):
     # checks if second number is 0 and if it is then it give a Not Defined Msg
    if num2 == 0.0:                                 
         print("Sorry But your Second number Was 0 and The result is Not Defined ")
    #If not the continues normally
    else:
        div_ans= float(num1/num2)
        print("Your quotint of 2 numbers is: ", div_ans)

#Defines the function for asking the user an operator
#gives operator defalt value as +
def calc(operator:str='+'):                     
    if operator== '+' :
        add(num1= float(input("Enter your first num:")),num2= float(input("Enter your second num:")))
    
    elif operator== '-' :
            sub(num1= float(input("Enter your first num:")),num2= float(input("Enter your second num:")))
    
        
    elif operator== 'x' :
            multi(num1= float(input("Enter your first num:")),num2= float(input("Enter your second num:")))    
    
    else :
            div(num1= float(input("Enter your first num:")),num2= float(input("Enter your second num:")))

    #Calls the funtion for operator
calc(operator= input("Enter the operator of the action you want to perform for example,\n enter + sign if you want to add,\n enter - sign if you want to subtract,\n enter x sign if you want to multiply \nand if you want to divide enter /   \n sign:"))