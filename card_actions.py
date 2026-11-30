def deal_card(deck:list,player:list)->int|str:
    card = deck.pop(0)
    player.append(card)
    return card

def calculate_hand_total (hand:list)->int:
    total = 0
    aces = 0
    for card in hand:
        if type(card) == int:
            total += card
        else:
            aces += 1
    if total >= 12:
        total += aces
    else:
        while aces > 0:
            if total + (aces-1) + 10 <= 21:
                total +=10
                aces -=1
            else:
                total += aces
                aces = 0
    return total
            
