import requests

from turtledemo.chaos import line


def dictionary():
    #word = input("What word would you like to find the definition of?")
    base_url = "https://api.dictionaryapi.dev/api/v2/entries/en"
    word = "word"
    url = f"{base_url}/{"tank"}"


    get = requests.get(url)
    print(get)


    if get.status_code == 200:
        definition = get.json()
        word = definition[0]['meanings'][1]


    word = str(word).replace("{", "")
    word = str(word).replace("}", "")
    word = str(word).replace("{'partOfSpeech'","'Part Of Speech:'")
    word = str(word).replace("[{'definition'","")
    word = str(word).replace("verb',", "verb'\n")
    word = str(word).replace("'definition'", "\n'Definition':")
    word = str(word).replace("'definitions'", "")
    word = str(word).replace("'synonyms'", f"\n'Synonyms'")
    word = str(word).replace("'antonyms'", "\n'Antonyms'")
    word = str(word).replace("'example'","\n'Example'")

    print(word)

    for x in range(len(word)):
        pass #Try to make the for loop create a new line after every mention of "dictionary" in the text

dictionary()


