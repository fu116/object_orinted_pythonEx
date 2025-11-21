class Computer:
    def __init__(self,store):
        self.store=store
    def __len__(self):    
             return len(self.store)
    def __getitem__(self,i):
        return self.store[i]
    def __repr__(self):
        return f"we have  {len(self)} types of  computers " 
    def __store__(self):
        return "Displaying store {} ".format(self.store)
                    


PC=Computer([])
PC.store.append("DELL")          
PC.store.append("HP")          
PC.store.append("MAC")          
PC.store.append("TOSHIBA") 

print(len(PC))
print(PC[0])
print(PC)
print(PC.__store__())
print(Computer.__store__(PC))






