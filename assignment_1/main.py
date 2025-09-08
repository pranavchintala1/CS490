import requests

data = {
    "UCID": "",
    "first_name": "",
    "last_name": "",
    "github_username": "",
    "discord_username": "",
    "favorite_cartoon": "",
    "favorite_language": "",
    "movie_or_game_or_book": "",
    "section": "" 
}

def populate_data():
    for key in data:
        while not data[key]:
            data[key] = input(f"Enter value for {key}: ")

if __name__ == "__main__":
    verified = ""
    while verified.lower() != "yes":
        populate_data()
        print("\n\n")
        verified = input("Is this information correct? (yes/no) ~ ")
        
    response = requests.post(
        url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info",
        headers = {"Content-Type": "application/json"},
        json = data
    )

    if response.status_code >= 200 and response.status_code < 300:
        print("Successfully uploaded data! Retrieving for verification...")
        response = requests.get(
            url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info",
            params = {"UCID": data["UCID"], "section": data["section"]}
        )
        print(response.json())
        print("Successfully found record in database!")
    else:
        print(f"Something went wrong when sending the request: {response.json()["message"]}")