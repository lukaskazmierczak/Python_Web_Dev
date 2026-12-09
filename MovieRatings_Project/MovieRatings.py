def view_all_movies():
    for name, rating in movies.items():
        print(f"{name} is rated {rating}")
    


def view_movie():
    name = input("What is the name of the movie that you would like to view? ")
    if name in movies:
        rating = movies[name]
        print(f"{name} is rated {rating}")
    else:
        print(f"Sorry, I couldn't find a movie called {name}.")


def add_movie():
    name = input("What is the name of the movie? ")
    rating = input("What is the rating of the movie? ")
    if name in movies:
        print(f"{name} is already in your movie list!")
        return
    movies[name] = rating
    print(f"Added {name} to your movies.")
    

def update_movie():
    name = input("What is the name of the movie? ")
    rating = input("What is the new rating of the movie? ")
    if name not in movies:
        print(f"{name} is not in your movie list!")
        return
    movies[name] = rating
    print(f"Changed the rating for the movie: {name}.")


def remove_movie():
    name = input("What movie would you like to remove? ")
    if name in movies:
        movies.pop(name)
        print(f"{name} was removed.")
    else:
        print(f"There is no movie called {name}")
options = """
    (1) View all watched movies (2) View movie rating 
    (3) Add movie               (4) Update movie rating 
    (5) Remove movie            (6) Exit
"""

movies = {"Troll Land": 0.1,
         "Shrek": 5}

while True:
    choice = input(options)
    if not choice.isdigit():
        print(f"{choice} is not a valid option.")
        continue
    choice = int(choice)

    if choice == 1:
        view_all_movies()
    elif choice == 2:
        view_movie()
    elif choice == 3:
        add_movie()
    elif choice == 4:
        update_movie()
    elif choice == 5:
        remove_movie()
    elif choice == 6:
        break
    else:
        print(f"{choice} is not a valid option.")
