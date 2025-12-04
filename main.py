sentence = input("Enter a sentence: ")
words_splitted = sentence.split()
print(("words_splitted: "),words_splitted)

reversed_words = words_splitted[::-1]
print(("reversed_words: "), reversed_words)


reversed_sentence = " ".join(reversed_words)
print(("reversed_sentence: "),reversed_sentence)
