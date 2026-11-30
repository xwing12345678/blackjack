from player_turn import get_player_score
from setup import deal_starting_hands,create_deck,shuffle_deck
from card_actions import calculate_hand_total
from computer_turn import play_computer_turn
from end import display_result

def play_game():
    #setup
    deck = create_deck()
    shuffle_deck(deck)
    player = []
    computer = []    
    deal_starting_hands(deck,[computer,player])
    #player turn
    final_player_score = get_player_score(player,deck)
    #checks if player auto lost only does computer turn if not
    if final_player_score <= 21:
        computer_score = play_computer_turn(computer,deck)
    else:
        computer_score = calculate_hand_total(computer)
    #calculates final result
    display_result(final_player_score,computer_score)

    
    