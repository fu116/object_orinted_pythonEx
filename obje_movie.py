class Movie:
    def __init__(self,Movie_title, Movie_director) :
        self.title=Movie_title
        self.director=Movie_director
    def show_movie(self):
        # return f"title:{self.title} ,Director :{self.director}"
        return "title:{} by Director :{}".format(self.title,self.director)

Movie_one=Movie("The Matrix", "wachowski") 
# print(Movie_one.title)
# print(Movie_one.show_movie())
# print(Movie.show_movie(Movie_one))
# print(Movie.__class__)
# print(int(12).__class__)
# print(True.__class__)

# class Grage:
#     def __init__(self, Basket):
#         self.cars=Basket
#     def __len__(self):
#         return len(self.cars)
    
#     def __getitem__(self,i):
#         return  self.cars[i] 

# car_one=Grage([])
# car_one.cars.append("ford")
# car_one.cars.append("marcedes")
# print(len(car_one)) 
# print(car_one[1])


class Garage:
    def __init__(self):
        self.cars=[]

  
    def __len__(self):
      return len(self.cars)    

   
    def __getitem__(self, i):
         return self.cars[i]
    
    def __repr__(self):
        return f"<Garage{self.cars}>"
    def __str__(self) :
        return f"Grage with {len(self)} cars"
     

ford=Garage()
ford.cars.append("focus")
ford.cars.append("fiesta")
print(ford.cars)
print(len(ford))
print(ford[0])
print(ford)
