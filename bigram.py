import random

text="the cat sat the cat ran the dog sat"
words=text.split()

word="the"

for step in range(8):
    print(word, end=" ")

    followers=[]
    for i in range(len(words)-1):
        if words[i]==word:
            followers.append(words[i+1])

    next_word=random.choice(followers)
    word=next_word
