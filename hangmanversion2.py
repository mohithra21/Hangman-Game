import random
words=["banana","happy","apple","mango","store","cloud","snake","funny","drink","water","storm","sunny","agent","build","python","animal","camera","Generate","CHat"]
hang=random.choice(words).lower()
print("Guess the letter word 6 chances to guess the word")
word=set(hang)
length=len(word)
crt=set()
wrong=set()
whole=set()
life=6
y=False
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
                c=hang.count(a) #count the letters in the word 
                crt.add(a)
                print("Guessed a letter correctly")
                print(f"the letter you guessed occur {c} times in the word")
            elif a in wrong:
                print("Already guessed the letter, It's wrong")
                print(f"remaing chances are {life}")
            elif a not in word:
                wrong.add(a)
                print("Incorrect guess")
                life-=1
                print(f"remaing chances are {life}")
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


            