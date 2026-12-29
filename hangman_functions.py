def position(hang,crt):
    x=[i if i in crt else "_" for i in hang ]
    display=" ".join(x)
    print(display)
def userinput():
    a=input()
    a=a.strip().lower()
    if a.isalpha():
        return a
    while not a.isalpha():
        print("Invalid input, enter only alphabets")
        a=input()
        a=a.strip().lower()
    return a
    
def validinput(a,crt,wrong,whole,life,word,hang):
    d=len(a) #length of the input
    if a.isalpha():
        if d==1:
            if a in crt:
                print("Already guessed,guess a unique letter")
                return life,False
            elif a in word:
                crt.add(a)
                print("Guessed a letter correctly")
                if word.issubset(crt):
                    return life,True
                else:
                    return life,False
                
            elif a in wrong:
                print("Already guessed the letter, It's wrong")
                return life,False
            elif a not in word:
                wrong.add(a)
                print("Incorrect guess")
                return life-1,False
                
            
        else:
            if a in whole:
                print("Incorrect,ALready guessed the same word")
                return life,False
            else:
                if a==hang:
                    return life,True
                else:
                    whole.add(a)
                    print("Incorrect!")
                    return life-1,False
                    
        
    


