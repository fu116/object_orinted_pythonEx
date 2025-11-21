
class Product :
    def __init__(self, product_name, product_price ):
        self.name=product_name
        self.price=product_price 

    def Prodct_Price(self):
        return f"{self.name} ... {self.price}$" 

Product_one=Product("LED 10x12 Dark screen" , 2200)
Product_two=Product("LCD projector medium" , 3500)
# print(Product_one.name)
# print(Product_two.name)

# print(Product_one.Prodct_Price())
# print(Product_two.Prodct_Price())
# print(Product.Prodct_Price(Product_one))



class Report:
    def __init__(self,Reporter,Time,Deparptment,Report):
        self.name=Reporter
        self.timeOfReport=Time
        self.Department=Deparptment
        self.content=Report
    def Open_report(self):
        return f"Greetings, i am {self.name} from {self.Department} department this is my {self.timeOfReport} report : {self.content}"


Report_One=Report("Eliyas", "Quarter year" , "Human Resource", "lorem ipsum doller sit amet consquter adpissing elite")

print(Report_One.Open_report())
print(Report_One.Department)



