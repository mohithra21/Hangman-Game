import random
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
hang=random.choice(words).lower()
print("Guess the letter word 6 chances to guess the word")
word=set(hang)
length=len(word)
crt=set()
wrong=set()
whole=set()
life=6
y=False
def position():
    x=[i if i in crt else "_" for i in hang ]
    display=" ".join(x)
    print(display)
print("Starting Hangman...")
position()
while(life>0 ):
    if word.issubset(crt):
        y=True
        break
    a=input()
    a=a.strip().lower()
    d=len(a) #length of the input
    if a.isalpha():
        if d==1:
            if a in crt:
                print("Already guessed,guess a unique letter")
                print(f"remaing chances are {life}")
            elif a in word:
                crt.add(a)
                print("Guessed a letter correctly")
                #print(f"the letter you guessed occur {c} times in the word")
            elif a in wrong:
                print("Already guessed the letter, It's wrong")
                print(f"remaing chances are {life}")
            elif a not in word:
                
                wrong.add(a)
                print("Incorrect guess")
                life-=1
                print(f"remaing chances are {life}")
            position()
        else:
            if a in whole:
                print("Incorrect,ALready guessed the same word")
                print(f"remaing chances are {life}")
            else:
                if a==hang:
                    y=True
                    break
                else:
                    whole.add(a)
                    print("Incorrect!")
                    life-=1
                    print(f"remaing chances are {life}")
                    
    else:
        print("Invalid input, enter alphabets")

if y:
    print(f"you have guessed the word correctly! {hang}")
else:
    print(f"Oops!better luck next time,the correct word is {hang}")


            