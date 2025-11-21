class Car:
    def __init__(self,name,price,color):
        self.name=name
        self.price=price
        self.color=color
    def AveragePrice(self):
        return sum(self.price)/len(self.price)
    def __len__(self):
        return len(self.price)    
    def __getitem__(self,i):
        return self.price[i]    

class Ev_Car(Car):
   def __init__(self,name,price,color,KPC):#KPC stands for kilometerr per charge
        super().__init__(name,price,color)
        self.kpc=KPC
        #  self.name=name
        #  self.price=price
        #  self.color=color
#    def AveragePrice(self):
#         return sum(self.price)/len(self.price)
   @property    
   def yearlyKPC(self):
       return self.kpc *150 


Tesla=Ev_Car("Tesla",[3000,4590,7990,8000] ,"black", 350)
 
print(Tesla.AveragePrice())
print(Tesla.name)
print(len(Tesla))
print(Tesla[2])
print(Tesla.yearlyKPC)