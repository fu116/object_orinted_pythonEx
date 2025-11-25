class continent():
    def __init__(self,name, area):
        self.name=name
        self.area=area
    def __repr__(self):
           return f"continent name: {self.name} area:{self.area}."  
    @classmethod
    def strings(cls,param1,param2):
         return f"{cls(param1,param2)}"
         

newcon=continent.strings("america",6700000)
print(newcon)


class country(continent):
     def __init__(self, name, area):
          super().__init__(name, area)   
          self.population=100000000

     def __repr__(self):
           return f"country name: {self.name} {self.area}"  
     

data_1=country.strings("ethiopia","23432647")
print(data_1)