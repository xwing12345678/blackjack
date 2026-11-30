
def calculate_winner(player_score:int,computer_score:int)->str:
    if not player_score <= 21:
        return 'You lose!'
    if not computer_score <=21:
        return 'You win!'
    if player_score == computer_score:
        return 'Draw'
    if not player_score > computer_score:
        return 'You lose!'
    return 'You win!'

def display_result(player_score:int,computer_score:int):
    print(f'Final score: You {player_score} | Computer {computer_score}')
    print(calculate_winner(player_score,computer_score))




