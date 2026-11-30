from card_actions import deal_card,calculate_hand_total
from validations import in_valid_choices

def get_player_score(player,deck)->int:
    player_stood = False
    valid_choices = ['d','s']
    total = calculate_hand_total(player)
    print('=== Blackjack ===')    
    while not (player_stood == True or total >= 21):
        choice = ""
        print(f'Your hand: {player} | Total: {calculate_hand_total(player)}')
        choice = input(f'Draw or stand? [d/s]: ')
        if not in_valid_choices(choice,valid_choices):
            print('Invalid choice, enter d or s!')
            continue
        if choice == 'd':
            card = deal_card(deck,player)
            print(f'You drew: {card}')
            total = calculate_hand_total(player)
            
        else:
            player_stood == True
            break    
    final_score = total
    print(f'Your hand: {player} | Total: {calculate_hand_total(player)}')
    return final_score




