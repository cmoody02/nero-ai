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

word1="it"
word2="was"
for step in range(30):
    print(word1, end=" ")

    followers=[]

    for i in range(len(words)-2):
        if words[i]==word1 and words[i+1]==word2:
            followers.append(words[i+2])


    next_word=random.choice(followers)
    word1=word2
    word2=next_word
    
print()
