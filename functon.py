Hardwares=[
    {
       "name": "4Gb RAM" , "price" : 1000
    },
    {
       "name": "1 Tera HDD " , "price" : 4000  
    },
    {
       "name": "8Gb RAM" , "price" : 2000  
    },
    {
       "name": "1 tera SSD" , "price" : 2000  
    },
]

   
def Price(Hardware):  
  price= Hardware["price"]
  new_price= price*2
  return new_price


def Name(Hardware):
   Name = Hardware["name"]
   return Name


def Display(Hardware):
    name=Name(Hardware)
    price=Price(Hardware)
    print(f"{name}................{price} ETB 💻 ") 
    if price < 4000 :
        print(f"we have  20 % discount on {name}")  


for Hardware in Hardwares:
    # print("welcome to NEXATEK 👋")
    Display(Hardware)



# def add(x ,y=5):
#     result= x+y 
#     print(x+y)

# add(2,)



students_mrak=[
    {
        "name" : "Eliyas" , "grades" : (81, 84,85 ,86 ,89)
    },

    {
        "name" : "Mohammed",  "grades" : (88, 94,75 ,76 , 99)
    },
    
    {
        "name" : "Eden"  ,"grades" : (71, 80,82 ,66 ,79)
    }
    ]


def Name(student):
     name=student["name"]  
     return name
def Grade(student):
    grade=student["grades"]  
    total= sum(grade)
    return total

def amount(student):
    mark=student["grades"]  
    length= len(mark)
    return length


def Average(student):
     name=Name(student)
     sumOfgrade=Grade(student) 
     lenOfgrade=amount(student)
     calculatedAvg= sumOfgrade / lenOfgrade
     if calculatedAvg > 70 :
        grade="A-"
     if calculatedAvg >80:   
        grade="A"
     print(f"{name} has got average of {calculatedAvg} and grade  {grade} ")


for student in students_mrak:
     Average(student)
    

