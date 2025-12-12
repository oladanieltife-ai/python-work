import random
print("welcome to pyflix, a data drive movie recommender")

name= input("what is your name")
age= input("how old are you")
favoriteGenre= input("what is your favorite genre of movie ( action movies,comedy movies,drama movies)").strip()
print("hello " + name  + " creating your data profile")

age= int(age)
if  age <  13:
   print("you are only allowed to watch drama movies")

action_movies = [
{"title": "Mad Max", "rating": 8.1},
{"title": "Extraction", "rating": 7.0},
{"title": "John Wick", "rating": 7.4}
    ]
comedy_movies = [
{"title": "Friends", "rating": 7.2},
{"title": "The Johnson", "rating": 6.5},
{"title": "My flatmate", "rating": 8.4}
    ]
drama_movies = [
{"title": "The Wedding Party", "rating": 9.0},
{"title": "Ginger", "rating": 8.7},
{"title": "My siblings and I", "rating": 6.4}

]
movie_set = {
    "action": action_movies,
    "comedy": comedy_movies,
    "drama": drama_movies
}
genre=[]
movie_list= movie_set
print(favoriteGenre)
print(movie_set[favoriteGenre])
print("analysing" + favoriteGenre +"movies")
print("top picks (high rating):")
for movie in movie_set[favoriteGenre]:
    print(movie["title"]+"("+ str(movie["rating"] )+")")

def suggest_movie(genre):
   return random.choice(genre)

suggested_movie=suggest_movie(movie_set[favoriteGenre])
print("suggested for you:" + suggested_movie["title"])

rating= int(input("rate movie on a scale of 1-5"))
if (rating ==5) and (rating>=4):
    print("Great! similar movies will be recommended")
elif rating ==3:
     print("okay! we will try something better next time")
elif rating<3:
    print("we will avoid similar movies")
else:
    print("not acceptable")

total= 0
average = sum(["rating"]) / len(int(movie_list))
print(average)

highest_rating = max(["rating"])
print(highest_rating)

# trending=[]
# for movie in movie_list:
#     if ["rating"] > 8:
#         trending.append(movie)
# for movie in trending:
#     print(movie["title"],movie["rating"])











    

