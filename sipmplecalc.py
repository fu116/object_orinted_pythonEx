# ask the user what he wnated to perform
# let the user choose an operator
# do the operation according to the users operator choice
def get_num():
   num1=input("enter the first number: ")
   num2=input("enter the second number: ")     
   return num1 ,num2

def ADD():
   num1,num2=get_num()
   total=int(num1) + int(num2)
   print(total) 

def MUL():
   num1,num2=get_num()
   total=int(num1) * int(num2)
   print(total) 


def DIV():
   num1,num2=get_num()
   result=int(num1) / int(num2)
   print(result)
   if int(num2) == 0:
      print("you are trying to devide by 0")


operations={
   "+":ADD,
   "*":MUL,
   "/":DIV
}


user_input=input( " enter  + for addition enter * for multiplication  enter / for division press X key to close the program:  ")

while user_input!= "X":
   if user_input in operations:
      performing_operation=operations[user_input]
      performing_operation()
   else:
      print("Unknown cmmand!")
 
   user_input=input( " enter  + for addition enter * for multiplication  enter / for division press X key to close the program:  ")
