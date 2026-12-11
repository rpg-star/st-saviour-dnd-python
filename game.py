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
        
        print_dramatic_text('You are stuck in a dusty storage room. You move some boxes around, and you find the exit! You gently open the door, and... ')
        print_dramatic_text('It\'s a pitch black hallway. You wander aimlessly, using the walls of the narrow hallway to guide you.')
        print_dramatic_text('You reach the end of the hallway, and theres another door. This door senses your presence, and the door knob lights up.')
        print_dramatic_text('You turn the door knob, and the fog settles. You are in... the computer lab? You see a genie, and their face looks strikingly familiar... It\'s Mr. Mazey!')
        print_dramatic_text('Mr Mazey: *in a very Austrian accent* You have walked right into my trap! \nYou are confused, because you don\'t seem to be in any danger...\n You see a second door, and you open it, hoping that it is the exit.')
        print_dramatic_text('The door leads to... the computer lab again? Each time you open a door to escape, 5 more appear before you! Mr Mazey laughs at your futile attempts at escaping.')
        print_dramatic_text('Mr Mazey: AHAHAHAHA!!!! You fool!I used my actual intelligence to trap you into an infinite while loop!!')
        print_dramatic_text('Mr Mazey: But one more thing... Since my only crime is supporting Saint Saviour High School, I will give you a way to escape, ja? Solve 3 puzzles, find an opening, and you can exit the loop. Open the door in the middle to get the first puzzle.')
        
        guess_number()
        print_dramatic_text('')
        card_game()
        player_1.battle()
        if player_1.is_alive:
            print('yay you won!!')
            break

