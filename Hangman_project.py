#hangman

#step 1
import random
from hangman_word import word_list
from hangman_stages import logo, stages
print("welcome to hangman")
print(logo)
print("you have 6 lives to guess the word")
#word_list = ["ardvark", "baboon", "camel"]
lives = len(stages) 
 
# to do randomly choose a word from the word_list and assign it to a variable called chosen_word.
chosen_word = random.choice(word_list)
word_length = len(chosen_word) 
underscor_list = []
for n in range(0, word_length) :
		underscor_list += '_' 
print(underscor_list)
print(stages[lives-1])
end_of_game = False
n = 1
while not end_of_game :
    print("would you like to chose a letter ?")
    guess = input("choose a letter: \n").lower()
    #for letter  in chosen_word :
    for char in range( 0 , word_length ):
        letter = chosen_word[char]
        if guess == letter :
            underscor_list[char] = letter
    print(underscor_list)
    if guess not in chosen_word :
        print("you lose a life")
        n+=1
        print(stages[lives-n])

    if "_" not in underscor_list :
        end_of_game = True
        print("you win ")
    if n == lives :
        end_of_game = True
        print("you lose")
        print(f"the word is {chosen_word}")
        
        