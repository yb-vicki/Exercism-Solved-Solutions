def get_rounds(number):

    return [number,number+1,number+2]


def concatenate_rounds(rounds_1, rounds_2):
   
    return rounds_1 + rounds_2


def list_contains_round(rounds, number):
    
    return number in rounds


def card_average(hand):
    
    return sum(hand) / len(hand)

def approx_average_is_average(hand):
    
    average_true = card_average(hand)
    n = (len(hand) % 2) + 1
    hand = sorted(hand)
    first_last = (hand[0] + hand[-1]) / 2
    middles_card = hand[n]
    if first_last == average_true or middles_card == average_true:
        return True
    return False

def average_even_is_average_odd(hand):
    
    even = []
    odd = []
    for index,card in enumerate(hand):
        if index % 2 == 0:
            even.append(card)
        else:
            odd.append(card)
    even_average = card_average(even)
    odd_average = card_average(odd)
    return even_average == odd_average

def maybe_double_last(hand):
    
    if hand[-1] == 11:
        hand[-1] = hand[-1]*2
    return hand
