user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()

while user_action !="X":   
   class APP:
       def __init__(self,MovieData):
         self.Movies=MovieData
       def __len__(self):
        return len(self.Movies)
       def __getitem__(self,i):
        return self.Movies[i]
    

       def __listmovie__(self):
             for movie in self.Movies:
                print( movie)
       def __serchmovie__(self):
             for movie in self.Movies:  
                  userSearch=input("enter title: ")
                  if userSearch==movie["movie_title"]:
                   print( movie)  
   if user_action=="A":
       movie=APP([])
       movie.Movies.append({
       "movie_title": input("Enter title: "),
       "movie_Director":input("Enter Diector: "),
       "movie_year": input("Enter release eyear: ")
        })
   if user_action=="L":
       movie.__listmovie__()
   if user_action=="F":    
       movie.__serchmovie__()

   user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()
    