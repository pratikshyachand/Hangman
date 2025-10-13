import random
import pyfiglet
from words import words


def get_word(level): # generates a random word out of words.py file according to difficulty level
  word = [word["word"] for word in words if word["level"]== level]
  return random.choice(word)

def get_level(): # captures the level of the game the user wants to play
  print("------ LEVELS ------")
  print("1. Easy")
  print("2. Medium")
  print("3. Hard")
  print("------ ------ ------")
  
  while True:
   try:
    level = int(input("Enter level: "))

   except ValueError:
    print("Please choose level number.")
    pass
   
   else:
     if level in [1,2,3]:
        return level
     else:
       print("Please choose 1, 2 or 3")
       pass

def hangman(): # main game - logic
  title = pyfiglet.figlet_format(">>>>>> Hangman <<<<<<", font = "standard") # renders text in standard font
  print(title)
  level = get_level() 
  print("-- Lets start the game --")
  lives = 7  # the user gets 7 lives/chances to make correct guess
  
  word = (get_word(level)).upper()
  word_set = set(word)
  used_letter = set()
  user_guess = ["_"]*len(word)
  print(" ".join(user_guess))


  while lives > 0 and word_set :
   print(f"You have {lives} lives left")
   print(f"Already used words: {used_letter}" if used_letter else ' ')

   guess = input("Enter letter: ").upper()

   
   if guess in used_letter:
     print("!!! The letter was already used. !!!")
     continue
   
   if guess in word_set:
    word_set.remove(guess)
    for i,c in enumerate(word):
      if c == guess:
       user_guess[i] = guess
      
   else:
    lives -= 1

   used_letter.add(guess)
   print(" ".join(user_guess))


  if word_set:
    print("Out of lives. You lost!")
  else:
    print("You guessed the word correctly. You won!")

    
 
hangman()

