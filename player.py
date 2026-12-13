import time
import random
from puzzles import print_dramatic_text
class Player:

    # create a constructor to be able to create an instance of this class
    def __init__(self, name: str):
        self.name = name
        self.points = 0
        self.health = 100
        self.armor = 10.0
        self.is_alive = True
        self.current_word = 0

    # subtracts the number inputted from the player's health, and if health is less than or equal to 0, is_alive becomes false
    def take_damage(self, damage: int):
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print(f'\n{self.name} took fatal damage!\n')
        else:
            print(f'\n{self.name} took {damage} points of damage!\n')
    def battle(self):
        enemy_health = 50

        print('|||||||||||||||||||||||||||||||||||')
        print('|||||||||| Battle Start! ||||||||||')
        print('|||||||||||||||||||||||||||||||||||')

        words = ['Boolean', 'True', 'False']

        # starts on the first wordd in the word bank. every time it loops, it moves on to the next word in the word bank
        # after it reaches the last one, it gors back to the first word, and this loop continues until either the enemy or player dies
        while enemy_health > 0 and self.is_alive == True:
            word = words[self.current_word]
            print('\nThe AI entity attacks!')
            self.take_damage(10)
            if self.is_alive == False:
                break

            print_dramatic_text('Now, it\'s your turn. The key to beating this monster is to use the words you collected from each room.\n')
            print_dramatic_text('Hint: The word is: ' + word + '. You can deal damage to the monster by typing it in 10 seconds or less. If you take too long, the monster deals damage to you!\n')
            print_dramatic_text('please type the word: ' + word + ' in 10 seconds!')

            # records the amount of time the player took to tyoe the word by subtricting the start time from the end time
            time1 =  time.time()
            typed = input('type: ')
            time2 = time.time()
            time_total = round(time2 - time1)

            # if the player spent 10 seconds or less and typed the word correctly, the enemy loses a random amount of health. otherwise, the playeer takes a random amount of damage
            if time_total <= 10:
                if typed == word:
                    damage_points = random.randint(10 , 20)
                    enemy_health -= damage_points
                    print(f'the AI entity took {damage_points} points of damage!')
            if time_total > 10 or typed != word:
                self.take_damage(random.randint(1 , 30))
                if self.is_alive == False:
                    break   
            if enemy_health <= 0:
                print('\nbattle over!!\n')
                break
            if self.current_word < len(words) - 1:
                self.current_word += 1
            else:
                self.current_word = 0

    
