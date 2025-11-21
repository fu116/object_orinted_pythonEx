user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()

Movies=[]

# Add Movies
def AddMovie():
    Movies.append({
     "movie_title": input("Enter title: "),
     "movie_Director":input("Enter Diector: "),
     "movie_year": input("Enter release year: ")
        })

# list of Movies 📃
def ListMovie(Movie):
        Title=Movie["movie_title"] 
        Director=Movie["movie_Director"]
        Year=Movie["movie_year"]
        counter=1
        print(f"{counter}.{Title} directed by {Director},{Year}. ")
        counter=counter+1  
        # print(f"title : {Title} directed by {Director},{Year}. ")

# Search for Movies 🔍
def FindMovie():
  for Movie in Movies:
        get_title= input("please enter the movie you wanted to search 🔍 : ")
        Title=Movie["movie_title"]
        Director=Movie["movie_Director"]
        Year=Movie["movie_year"]
        if get_title==Title:
           print("Movie found !")
           print(f"title : {Title} directed by {Director}, {Year}")
        #    print(f"title : {Title} directed by {Director}")

while user_action !="X" :
    if user_action=="A":
            AddMovie()
    if user_action=="L":
        for Movie in Movies:
            ListMovie(Movie)
    if user_action=="F":
            FindMovie()
        
    user_action= input("Enter F to find 🔍 movie ,A to add ➕ movie , and  L  📃 to see list of movies you have wached  or enter X to close the site:  ").capitalize()     