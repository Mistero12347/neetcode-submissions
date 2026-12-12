def get_longer_word(word1: str, word2: str) -> str:
    first_word = len(word1)
    second_word = len(word2)
    
    if first_word > second_word:
        return word1
    elif second_word > first_word:
        return word2
    else:
        return word1
    pass



# do not modify below this line
print(get_longer_word("yellow", "orange"))
print(get_longer_word("red", "blue"))
print(get_longer_word("green", "blue"))
