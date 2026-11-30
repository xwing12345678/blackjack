from random import shuffle
from card_actions import deal_card

def create_deck()->list:
    cards = []
    for i in range (4):
        cards.append("A")        
        for i in range(2,11):
            cards.append(i)
        for i in range(3):
            cards.append(10)
    return cards

def shuffle_deck(deck:list)->list:
    shuffled_deck =  shuffle(deck)
    return shuffled_deck

def deal_starting_hands(deck:list,player_list:list)->none:
    for i in range (2):
        for player in player_list:
            deal_card(deck,player)



