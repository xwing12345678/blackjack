from card_actions import deal_card,calculate_hand_total

def play_computer_turn(computer:list,deck:list)->int:
    print("Computer's turn")
    total = calculate_hand_total(computer)
    print(f"Computer's hand: {computer} | Total: {total}")
    while not total > 17:
        card = deal_card(deck,computer)
        print(f'Computer draws: {card}')
        total = calculate_hand_total(computer)
        print(f"Computer's hand: {computer} | Total: {total}")
    return total

    