import random
import time

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def reveal_combo():
    pass

def blackjack():
    print_dramatic_text('i\'m so bored!! can you play cards with meee? ')
    card_categories = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    cards_list = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
    deck = [(card, category) for category in card_categories for card in cards_list]
    def card_value(card):
        if card[0] in ['Jack', 'Queen', 'King']:
            return 10
        elif card[0] == 'Ace':
            return 11
        else:
            return int(card[0])
    random.shuffle(deck)
    player_card = [deck.pop(), deck.pop()]
    dealer_card = [deck.pop(), deck.pop()]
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
    
def maze():
    pass

def guess_number():
    win_or_lose = True
    is_wrong = True
    num = random.randint(1, 10)
    while win_or_lose:
        print_dramatic_text('I am thinking of a number between 1 - 10. Can you guess it?')
        while is_wrong:
            temp = int(input('Guess: '))
            if temp > 0 and temp < 11:
                guess = temp 
                break  
            else:
                print('The guess needs to be from 1 - 10!')
        if guess == num:
            win_or_lose = False
            print('You won! Here is one of the hints for the puzzle: ')
            break
        else:
            print('incorrect! try again.')

def memory():
    pass
def correct_combination():
    # make it look like a lock or smth
    pass