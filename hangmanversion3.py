import random
from hangman_functions import position, userinput, validinput
words=["banana","happy","apple","mango","store","cloud","snake","funny","drink","water","storm","sunny","agent","build","python","animal","camera","Generate","CHat","tiger", "zebra", "horse", "rabbit", "monkey", "parrot", "dolphin", "giraffe", "elephant", "penguin",
"grape", "orange", "papaya", "cherry", "lemon", "guava", "melon", "carrot", "potato", "tomato",
"river", "ocean", "forest", "desert", "mountain","valley", "flower", "garden", "rainbow",
"laptop", "mobile", "keyboard", "monitor", "printer", "network", "server", "program", "robot", "circuit",
"school", "library", "pencil", "window", "bridge", "rocket", "planet", "guitar", "market", "doctor","volcano", "earthquake", "tornado", "hurricane", "avalanche",
"waterfall", "glacier", "canyon", "island", "swamp",
"octopus", "penguin", "kangaroo", "cheetah", "peacock",
"crocodile", "butterfly", "scorpion", "flamingo", "squirrel",
"telescope", "microscope", "calculator", "headphones", "microchip",
"database", "software", "hardware", "algorithm", "variable",
"function", "compiler", "debugging", "wireless",
"architecture", "astronomy", "geography", "literature", "philosophy",
"calendar", "compass", "lantern", "backpack", "umbrella",
"festival", "sculpture", "painting", "photography", "instrument"]
hang="banana" #random.choice(words).lower()
print("Guess the letter word 6 chances to guess the word")
word=set(hang)
length=len(word)
crt=set()
wrong=set()
whole=set()
life=6
y=False
print("Starting Hangman...")
position(hang,crt)
while(life>0):

    inp= userinput()
    life,y=validinput(inp,crt,wrong,whole,life,word,hang)
    if y:
        print(f"you have guessed the word correctly! {hang}")
        break
    position(hang,crt)
    print(f"remaining chances are {life}")
if not y:
    print(f"Oops!better luck next time,the correct word is {hang}")