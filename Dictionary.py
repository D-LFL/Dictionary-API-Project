import requests

def dictionary():
    #word = input("What word would you like to find the definition of?")
    base_url = "https://api.dictionaryapi.dev/api/v2/entries/en"
    word = "word"
    url = f"{base_url}/{word}"


    get = requests.get(url)
    print(get)


    if get.status_code == 200:
        definition = get.json()
        word = definition[0]['meanings'][1]
        print(word)

dictionary()


