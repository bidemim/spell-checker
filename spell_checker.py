def spell_checker():
    # Get user input
    text = input("Write text: ")
    words = text.split()
    wordlist = []

    # read local file
    with open("wordlist.txt") as file:
        for line in file:
            line = line.replace("\n", "")
            wordlist.append(line)

    # check if words in text exist in local file
    for word in words:
        if word.lower() not in wordlist:
            text = text.replace(word, f"*{word}*")
    print(text)
spell_checker()

