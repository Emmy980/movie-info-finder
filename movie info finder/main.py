import requests
import key

end_point = "https://www.omdbapi.com/"

def get_info(title):
    params = {
        "t": title,
        "apikey": key.api_key
    }
    response = requests.get(end_point, params=params)

    if response.status_code != 200:
        print("Error fetching movie data.")
        return None
    data = response.json()
    # print(data)

    info = {
        "Title" : data["Title"],
        "Year"  : data["Year"],
        "Genre" : data["Genre"],
        "Director" : data["Director"],
        "Plot summary" : data["Plot"],
        "IMDB_rating" : data["Ratings"][0]["Value"]
    }
    return info
    


def run():
    title = input("Enter a title: ").title()
    
    result = get_info(title)
    if result:
        print(f"Movie info for '{result['Title']}':")
        print(f"Year          : {result['Year']}")
        print(f"Genre         : {result['Genre']}")
        print(f"Director      : {result['Director']}")
        print(f"Plot summary  : {result['Plot summary']}")
        print(f"IMDB rating   : {result['IMDB_rating']}")
    else:
        print(f"Sorry, we could not find any information for '{title}'.")

run()

