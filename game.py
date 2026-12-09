import random
import time

from draw import draw_d20, draw_d6, draw_d4
from player import Player
from puzzles import guess_number, print_dramatic_text, card_game
# from the file import the class

if __name__ == '__main__':
    
    name = input('Name: ')

        # create a new player
    player_1 = Player(name)

    while player_1.is_alive:
        print('Your name is ' + player_1.name)
        print_dramatic_text('')
        guess_number()
        card_game()
        player_1.battle()


    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)
