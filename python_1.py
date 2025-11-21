nums=[75,76,77,50,81,63,84]
for num in nums:
    if num == 50:
      print(f"{num} discovered")
      break
    print(num)


userInput=input("enter : ").capitalize()

while userInput!="d":
    if userInput =="N":
        print("you name is Fuad")
        break 
    else:
       print("unknown command")
       break


# userInput=input("enter : ").capitalize()


incremented_nums=[ num*2 for num in nums]
print(incremented_nums)




















