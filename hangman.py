print("hello hangman!!")

name=input("enter your name:")
print("welcome",name)
print("nice to meet you")

import random

words=["apple","banana","mango","soap","instagram","orange","python","computer"]
secret_word=random.choice(words)
guessed_letters=[]
attempts=6

play_again="yes"

while play_again=="yes":
    attempts=6
    guessed_letters=[]
    secret_word=random.choice(words)
    
    print("welcome to hangman",name)
    print("you have",attempts,"attempts.")
    print("_"*len(secret_word))
    
    while attempts > 0:
        guess=input("guess a letter: ").lower()
        if not guess.isalpha():
            print("only alphabets are allowed!")
            continue
        
        if len(guess)!=1:
            print("please enter the one letter")
            continue
            
        if guess in guessed_letters:
            print("you already guessed that leter!")
            continue
        guessed_letters.append(guess)
        
        if guess in secret_word:
            print("correct guess!")
        else:
            attempts-=1
            print("wrong guess!")
            print("attempts left:",attempts)
        
        display=""
            
        for letter in secret_word:
                if letter in guessed_letters:
                    display+=letter
                else:
                    display += "_"
                    
        print("word:",display)
        
        if display==secret_word:
                print("Congratulations! you won!")
                break
        if attempts==0:
            print("game over!!")
            print("the secret word was:",secret_word)
            break    
    play_again=input("do you want to play again?(yes/no):").lower()

print("thanks for playing!")