import random
import time

from draw import draw_d20, draw_d6, draw_d4
from player import Player
from puzzles import guess_number, print_dramatic_text, card_game
# from the file import the class

if __name__ == '__main__':

        # let user type their name
    name = input('Name: ')

        # create a new player
    player_1 = Player(name)

    while player_1.is_alive:
        print('Your name is ' + player_1.name)
        
        print_dramatic_text('You are stuck in a dusty storage room. You move some boxes around, and you find the exit! You gently open the door, and... ')
        print_dramatic_text('It\'s a pitch black hallway. You wander aimlessly, using the walls of the narrow hallway to guide you.')
        print_dramatic_text('You reach the end of the hallway, and theres another door. This door senses your presence, and the door knob lights up.')
        print_dramatic_text('You turn the door knob, and the fog settles. You are in... the computer lab? You see a genie, and their face looks strikingly familiar... It\'s Mr. Mazey!')
        print_dramatic_text('Mr Mazey the Genie: *in a very Austrian accent* You have walked right into my trap! \nYou are confused, because you don\'t seem to be in any danger...\n You see a second door, and you open it, hoping that it is the exit.')
        print_dramatic_text('The door leads to... the computer lab again? Each time you open a door to escape, 5 more appear before you! Mr Mazey laughs at your futile attempts at escaping.')
        print_dramatic_text('Mr Mazey the Genie: AHAHAHAHA!!!! You fool! I have trapped you in an infinite while loop!!')
        print_dramatic_text('Mr Mazey the Genie: But one more thing... Since my only crime is supporting Saint Saviour High School, I will give you a way to escape, ja? Clear 3 rooms, find an opening, and you can exit the loop. Open the door in the middle to get the first room.')

        print('\n\n/////// Room 1 ///////\n\n')

        guess_number()

        print('\n\n/////// Room 2 ///////\n\n')

        print_dramatic_text('You find yourself in a mall. People walk to your left and right, shoving you to get to their shopping. It\'s snowing outside, and everyone is dressed for the winter season. In the distance, you see a man that stands out from the crowd.')
        print_dramatic_text('You walk toward him. Unlike everyone else in the mall, he is dressed for the summer. He wears a t-shirt and shorts, and has a plaid scarf around his neck. He stares at you while munching on baby carrots. It\'s Mr Mazey again!!')
        print_dramatic_text('Mr Mazey the Mystery Man: You can\'t escape by standing there, waiting for the loop to end.')
        print_dramatic_text('He brings you to one of the shops, and the setting changes. You are now in Gatsby\'s mansion, and you are a guest at his party. Wait, does that mean you\'re Nick?!')
        print_dramatic_text('You go outside to collect your thoughts, and to hopefully find a hint. You search Gatsby\'s blue garden for clues, but you could only find moths, attracted to the lights that shined like stars. After a few minutes, people gathered in the garden, and you decided to go back inside.')
        print_dramatic_text('The opulence of the mansion overwhelms you. Your eyes wander in awe, unsure of where to focus on. As you walk around, you see a little girl and you wonder why someone brought her to a party. She makes eye contact with you, waving a deck of cards excitedly.\n')
        
        card_game()

        print_dramatic_text('The card\'s light dims, and the card disintegrates in your hand. A door appears before you, and there is a slight blue glow around it. If Mr Mazey wasn\'t lying, this is the last room. Your hand tenses at the doorknob, hesitating to open the door.')
        print('\n\n/////// Room 3 ///////\n\n')
        print_dramatic_text('Once again, you gently open the door, and the blue light gets stronger. That familiar insense reaches your nostrils, and a tiredness overwhelms you. As you fight your eyes from closing, you look around the room.')
        print_dramatic_text('You are in the computer lab, but this time, there is a class. They turn to face you, and all of them look the same. They\'re all Mr Mazey?! They look at you and laugh at your disbelief.')
        print_dramatic_text('In a blink, the students are gone. In their place, all of the computers merged into one entity. The computers all show the blue screen of death, and glow a blue so bright that it hurts your eyes.')
        print_dramatic_text('You look up, and you see that the room does not have a ceiling. Mr Mazey hovers over the computer entity, controlling it like a puppet.')
        print_dramatic_text('Mr Mazey the Mastermind: You may have been able to clear the other 2 rooms, but with the AI (Actual Intelligence) I built, you stand no chance!')
        print_dramatic_text('The computer entity dashes toward you.')

        player_1.battle()

        if player_1.is_alive:
            print_dramatic_text('The AI entity has been defeated, and a screen pops up in front of you. It shows the code that trapped you in this loop. You find the part that makes the loop infinite: the "While True:" statement.\n')
            print('Hint: Type "False" to change it from true to false!\n')

            choice = True
            while choice:
                type_false = input('type: ')

                if(type_false == 'False'):
                    print_dramatic_text('The smell of insense grows stronger, and it knocks you out.')
                    print('\n||||| you have escaped!!! |||||\n')
                    print_dramatic_text('Your alarm rings, and you wake up. You are in the comfort of your home once again, finally outside of that loop.')
                    print('\n||||| Game End |||||\n')
                    choice = False
                    break
                else:
                    print('Seriously?')
            break
        
    if player_1.is_alive == False:
        print_dramatic_text('You were unable to escape the loop. Every iteration, your brain loses power, and eventually, you become one of the chips used to power the AI entity.')
 
