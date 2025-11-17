import random

#function for return random card
def deal_cards():
    cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card


# function for calculate score
def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

#function for compare scores and return the results
def compare_scores(u_score, c_score):
    if u_score==c_score:
        return "Draw 🙃"
    elif c_score==0:
        return "Lose, opponent has BlackJack 😱  "
    elif u_score==0:
        return "win with a BlackJack 😎"
    elif u_score>21:
        return "you went over, you lose 😭"
    elif c_score>21:
        return "opponent went over, you win 😁"
    elif u_score>c_score:
        return "you win ☺️"
    else:
        return "you lose 😑"



def play_game():

    #lists for store randomly selected user's cards and computer's cards
    user_cards=[]
    computer_cards=[]
    user_score = -1
    computer_score = -1

    #variable for store boolean which says game over or not
    is_game_over = False

    #loop for append selected cards to user_cards list and computer_cards list
    for i in range(2):
        user_cards.append(deal_cards())
        computer_cards.append(deal_cards())

    #this loop is for append cards to user and calculate score
    while not is_game_over:
        #calculate the scores
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"your cards : {user_cards}. your score = {user_score}")
        print(f"computer's 1st card : {computer_cards[0]}.")

        #check whether game over or not
        if user_score==0 or computer_score==0 or user_score>21:
            is_game_over= True
        else:
            user_should_deal=input("type 'y' to get another card. type 'n' to pass : ")
            if user_should_deal=='y':
                user_cards.append(deal_cards())
            else:
                is_game_over=True

    #give cards to computer if computer_score!=0 and computer_score<17
    #this loop is for append cards to computer and calculate score
    while computer_score!=0 and computer_score<17:
        computer_cards.append(deal_cards())
        computer_score = calculate_score(computer_cards)

    #print the final results
    print(f"your final cards : {user_cards}. your final score : {user_score}")
    print(f"computer's final cards : {computer_cards}. computer's final score : {computer_score}")
    print(compare_scores(user_score,computer_score))


#loop that runs the game multiple times until user want to exit
while input("do you want to play the BlackJack game..type 'y' for yes and 'n' for no : ")=='y':
    play_game()
    print("\n" * 2)