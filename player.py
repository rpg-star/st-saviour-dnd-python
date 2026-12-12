import time
import random
from puzzles import print_dramatic_text
class Player:
    
    def __init__(self, name: str):
        self.name = name
        self.points = 0
        self.health = 100
        self.armor = 10.0
        self.is_alive = True
        self.current_word = 0

    def take_damage(self, damage: int):
        # self is the first argument bc you need to have an instance of the class in order to call this function
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print(f'{self.name} took fatal damage!')
        else:
            print(f'{self.name} took {damage} points of damage!')
    def battle(self):
        enemy_health = 50
        print_dramatic_text('you walk down the hallway, but you see a figure in the distance...')
        print('|||||||||| Battle time! ||||||||||')

        words = ['Boolean', 'word2', 'word3', 'word4']
        # word = words[self.current word]
        # self.current_word += 1
        # if self.current_word >= len(words):
        #     self.current_word = 0
        
        while enemy_health > 0 and self.is_alive:

            word = words[self.current_word]
            print('The monster attacks!')
            self.take_damage(random.randint(0,60))

            print_dramatic_text('Now, it\'s your turn. The key to beating this monster is to use the words we collected from each puzzle.')
            print_dramatic_text('The word is: ' + word + '. You can deal damage to the monster by typing it in 10 secodns or less. If you take too long, the monster deals damage to you!')
            print_dramatic_text('please type the word: ' + word + ' in 10 seconds!')
            time1 =  time.time()
            typed = input('type: ')
            time2 = time.time()
            time_total = round(time2 - time1)

            if time_total <= 10:
                if typed == word:
                    damage_points = random.randint(1 , 50)
                    enemy_health -= damage_points
                    print(f'the monster took {damage_points} points of damage!')
            if enemy_health <= 0:
                print('battle over!!')
                break
            else:
                self.take_damage(random.randint(1 , 60))
                if self.is_alive == False:
                    break

            if self.current_word < len(words):
                self.current_word += 1

            else:
                self.current_word = 0

    
