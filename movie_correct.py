user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()

Movies=[]

# Add Movies
def AddMovie():
    Movies.append({
     "movie_title": input("Enter title: "),
     "movie_Director":input("Enter Diector: "),
     "movie_year": input("Enter release eyear: ")
        })
    
# list of Movies 📃
def ListMovie():
    for Movie in Movies:
         print_mOvie(Movie) 


def print_mOvie(Movie):
     Title=Movie["movie_title"] 
     Director=Movie["movie_Director"]
     Year=Movie["movie_year"]
     print(f"title : {Title} directed by {Director},{Year}. ")


def FindMovie():
   get_title= input("please enter the movie you wanted to search 🔍 : ")
   for Movie in Movies:
         if get_title == Movie["movie_title"]:
            #  print("Movie found !")
               print_mOvie(Movie)           



user_options={
      "A":AddMovie,
      "L": ListMovie,
      "F":FindMovie
}

while user_action !="X" :
    if user_action in user_options:
        selected_function=user_options[user_action]  
        selected_function()      
    else:
         print("unknown command ⁉ please try again.") 
        
    user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()             