import random
import time

from draw import draw_d20, draw_d6, draw_d4
from player import Player
from puzzles import guess_number, print_dramatic_text, blackjack
# from the file import the class

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?
    # idea:
        # a game of various puzzles (random). the puzzzles are random, and eaach solved puzzle adds points
        # different endings for different point ranges
        # puzzles: maze, memory game??, ping pong???, snake??????, type correct combination or smth?, number guessing
            # or the solution to each puzzle is the answer to win the game (escape room type shi)
    name = input('Name: ')

        # create a new player
    player_1 = Player(name)
    print('Your name is ' + player_1.name)
    print_dramatic_text('Our adventure begins in a shady tavern ...')
    guess_number()
    blackjack()
    
    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)
