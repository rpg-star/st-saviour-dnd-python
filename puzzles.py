import random
import time

def print_dramatic_text(text: str, delay=0.04):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def reveal_combo():
    pass

def card_game():
    print_dramatic_text('little girl: i\'m so bored!! can you play cards with meee? ')
    print_dramatic_text('You: I guess I can...')
    print_dramatic_text('little girl: yayyyy!!! lemme teach you how to play!!')
    print_dramatic_text('little girl: basically, the goal of the game is to get as close to 21 as possible without going over.')
    print_dramatic_text('little girl: you get 2 cards that are both face up, and i get 1 card face up and 1 card face down.')
    print_dramatic_text('little girl: the numbered cards are worth the value on the card, the royal cards are worth 10, and the ace is worth 11.')
    print_dramatic_text('little girl: i\'ll give you 2 cards, and you can ask me for another card. if you think you can\'t get closer to 21 without going over, you can tell me to stop.')
    print_dramatic_text('little girl: after you go, i\'ll flip my second card. if the total value of my cards is less than 17, i have to draw another card unitl the value of the cards add up to 17. ')
    print_dramatic_text('little girl: if the value of my cards are greater than yours without exceeding 21, I win. If the value of your cards is greater than miine without exceeding 21, you win. If one of us has a card value of exactly 21, that person wins. if we have the same value, it\'s a draw')
    print_dramatic_text('little girl: now that you know the rules, lets play!')


    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    cards_list = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
    # assigns a suit to a card
    deck = [(card, suit) for suit in suits for card in cards_list]

    # assigns value to royal cards and ace
    def card_value(card):
        if card[0] in ['Jack', 'Queen', 'King']:
            return 10
        elif card[0] == 'Ace':
            return 11
        else:
            return int(card[0])
    
    # shuffles the deck, and gives the player and dealer 2 cards respectively
    random.shuffle(deck)
    player_card = [deck.pop(), deck.pop()]
    dealer_card = [deck.pop(), deck.pop()]

    # adds card value of player and dealer respectively, and allows the player to increase their score 
    while True:
        player_score = sum(card_value(card) for card in player_card)
        dealer_score = sum(card_value(card) for card in dealer_card)
        print("Cards Player Has:", player_card)
        print("Score Of The Player:", player_score)
        print("Dealer's Visible Card:", dealer_card[0])  # only one card shown
        print("\n")

        choice = input('What do you want? ["play" to request another card, "stop" to stop]: ').lower()
        if choice == "play":
            new_card = deck.pop()
            player_card.append(new_card)
        elif choice == "stop":
            break
        else:
            print("Invalid choice. Please try again.")
            continue

    # checks winning and losing conditions (player/ dealer went over 21, player has 21 or has a higher score than dealer, etc)
        if player_score > 21:
            print("Cards Dealer Has:", dealer_card)
            print("Score Of The Dealer:", dealer_score)
            print("Cards Player Has:", player_card)
            print("Score Of The Player:", player_score)
            print("Dealer wins (Player Loss Because Player Score is exceeding 21)")
            break
    while dealer_score < 17:
        new_card = deck.pop()
        dealer_card.append(new_card)
        dealer_score += card_value(new_card)

    print("Dealer reveals cards:", dealer_card)
    print("Dealer's Score:", dealer_score)
    print("\n")

    if dealer_score > 21:
        print("Player wins (Dealer Loss Because Dealer Score is exceeding 21)")
    elif player_score > dealer_score:
        print("Player wins (Player Has Higher Score than Dealer)")
    elif dealer_score > player_score:
        print("Dealer wins (Dealer Has Higher Score than Player)")
    else:
        print("It's a tie.")
    
    print("Final Cards - Player:", player_card, "Score:", player_score)
    print("Final Cards - Dealer:", dealer_card, "Score:", dealer_score)
    print('\n')

    print_dramatic_text('You: Where did you learn this game? I don\'t think little kids should be playing this...')
    print_dramatic_text('little girl: my dad taught me how to play!! my mom said that i shouldn\'t play with cards, but i think she says that because she doesn\'t know how to play')
    print_dramatic_text('A woman comes rushing to you, panicking. She looks at the child next to you, and sighs in relief. Wait... it\'s Daisy Buchanan!')
    print_dramatic_text('Daisy: Oh Nick, thank you for keeping my dear Pammy safe! I would love to catch up but I can\'t let Tom find us here. Come to my house next week for dinner!')
    print_dramatic_text('Daisy and her daughter, Pammy, leave the party. You notice that Pammy left the deck of cards on the floor, and you pick it up out of curiosity. The box was open, and all the cards fell on the floor. All of them have a red back, except one.')
    print_dramatic_text('The card glows blue, and rises from the floor. It places itself in the palm of your hand, and you flip it. This time, two words are revealed: "True" and "False".')

def guess_number():
    print_dramatic_text('You enter the door, and it\'s dark again. The room is subtly lit by blue LED lights, and the smell of insense overwhelms you.')
    print_dramatic_text('The lights brighten, and y ou can actually see the room. It seems to belong to a fortune teller, with beautiful tapestry draped over the walls. You also see kombucha bottles scattered across the floor.')
    print_dramatic_text('In the center of the room, there is a wooden table with a blue orb. A man, dressed in argyle, sits at the table. He stares at you, and his face...')
    print_dramatic_text('It\'s Mr. Mazey again!! But his face looks.. off. He has the expresion of someone who looked too far into the future, trapped by the bounnds of time. You feel bad for him, until you remember that he trapped you in this place.')
    print_dramatic_text('He signals for you to sit at the table, and a chair materializes out of the air.\n')
    print_dramatic_text('Mr Mazey the Fortune Teller: SISTERSSSSSSS!')
    print_dramatic_text('Three witches, dressed in argyle robes, appear before you. Their faces are revealed, and they all look familiar... ')
    print_dramatic_text('It\'s Ms. Donahue, Ms. Hurwitz, and Ms. Ulgen! They circle around you, and all four of them chant: Fair is foul, and foul is fair. Guess a number if you dare.\n')
    
    win_or_lose = True
    is_wrong = True
    num = random.randint(1, 10)

    # player can guess the number any number of times until they guess it correctly
    while win_or_lose:
        print('Hint: guess a number between 1 - 10.')
        while is_wrong:

            # checks to make sure that the player did not input an invalid guess
            temp = int(input('Guess: '))
            if temp > 0 and temp < 11:
                guess = temp 
                break
            else:
                print('The guess needs to be from 1 - 10!')
        # checks if the player's guess is the correct number
        if guess == num:
            win_or_lose = False
            print_dramatic_text('Fate has granted you a win. Hark! the word is "Boolean".')
            print_dramatic_text('A thick fog envelops the room, and you get a little dizzy. The scent of insense grows stronger, almost knocking you out. Your vision momentarily fades, but returns to normal.')
            print_dramatic_text('The room is empty, and the smell of insense fades away. The orb displays the word "Boolean".')
            print_dramatic_text('A door appears before you, inviting you to enter the next room. As it opens, you hear loud chatter. You cross the door, and your eyes struggle to adjust to the brighter light.')
            break

        # tells the player if their guess is greateer or lesser than the correct number
        if guess > num:
            print(f'The number is less than {guess}\n')
        elif guess < num:
            print(f'The number is greater than {guess}\n')

