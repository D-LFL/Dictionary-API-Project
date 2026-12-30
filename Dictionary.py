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
    ph = []
    for x in range(len(word)):
        if (word[x] == 's' and word[x + 1] == 'y' and word[x + 2] == 'n') or (
                word[x] == 'a' and word[x + 1] == 'n' and word[x + 2] == 't'):
            count += 1
            word = str(word).replace("verb',", "verb', \n")
            word = str(word).replace("'synonyms'", f"\n '{count}.synonyms'")
            word = str(word).replace("'antonyms'", "\n 'antonyms'")

        if count > 1:
            if (word[x] == 's' and word[x + 1] == 'y' and word[x + 2] == 'n'):
                pass
                # try remove the set of synonyms and antonyms following the first set

    # print(str(word).replace("verb',", "verb', \n"))
    # print(str(word).replace("verb',", "verb', \n"))
    # print(str(word).replace("verb',", "verb', \n"))
    print(word)

dictionary()


