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
        print('Battle!\nHINT: in order to win, use the words we collected from each puzzle!')

        # words = ['word1', 'word2', 'word3', 'word4']
        # word = words[self.current word]
        # self.current_word += 1
        # if self.current_word >= len(words):
        #     self.current_word = 0
        
        while enemy_health > 0 and self.is_alive:

            print('The x attacks!')
            self.take_damage(random.randint(0,60))

            print_dramatic_text('Now, it\'s your turn. Do you remember the first word?')
            while True:
                if(input('yes       no\n') == 'yes' or input('yes       no\n') == 'Yes' or input('yes       no\n') == 'Y'):
                    print_dramatic_text('Great! I can always count on you to remember these things :)')
                    break
                elif(input('yes       no\n') == 'no' or input('yes       no\n') == 'No' or input('yes       no\n') == 'N'):
                    print_dramatic_text('I thought you would remember...\n It\'s ok, the first word is word1!')
                    break            
                else:
                    print('this is a yes or no question, please type in yes or no\n')
                    continue

            print_dramatic_text('please type word1 in 10 seconds!')
            time1 =  time.time()
            typed = input('type: ')
            time2 = time.time()
            time_total = round(time2 - time1)

            if(time_total <= 10):
                damage_points = random.randint(1 , 50)
                enemy_health -= damage_points
                print(f'the monster took {damage_points} points of damage!')
                if(enemy_health <= 0):
                    print('battle over!!')
                    break
            else:
                self.take_damage(random.randint(1 , 60))

    
