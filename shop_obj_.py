class Shop:
      def __init__(self):
            self.products=[]


      def __len__(self):
            return len(self.products)

      def __getitem__(self,i):
            return self.products[i]   
  
 
      def __repr__(self) :
            return "we have more than {} products in our store".format(len(self.products))      
      
tech=Shop()      
tech.products.append("Laptop")
tech.products.append("Hard disk")
tech.products.append("RAM")
print(tech[2])
print(len(tech))
print(tech)