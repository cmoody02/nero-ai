import random

text=open("training_text.txt", encoding="utf-8").read().lower()
text=text.replace('"', "")
text=text.replace(".", " .")
text=text.replace(",", " ,")
text=text.replace("?", " ?")
text=text.replace("!", " !")
text=text.replace(";", " :")
text=text.replace(":", " :")
words=text.split()

word="the"

for step in range(30):
    print(word, end=" ")

    followers=[]
    for i in range(len(words)-1):
        if words[i]==word:
            followers.append(words[i+1])

    next_word=random.choice(followers)
    word=next_word
print()
