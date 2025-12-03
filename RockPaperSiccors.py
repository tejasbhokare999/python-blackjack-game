import random

def get_choices():
    player_choice= input("Enter your choice (rock,paper,siccors)")
    options=["rock","paper","siccors"]
    computer_choice=random.choice(options)
    choices={
        "player":player_choice,
        "computer":computer_choice
    }
    return choices

def check_win(player,computer):
    print(f"you chose {player}, computer chose {computer}")

    if(player==computer):
        return "it is an tie"
    
    elif(player=="rock"):
        if(computer=="paper"):
            return "computer wins"
        else:
            return "you win"
        
    elif(player=="paper"):
        if(computer=="siccors"):
            return "computer wins"
        else:
            return "you win"
        
    elif(player=="siccors"):
        if(computer=="rock"):
            return "computer wins"
        else:
            return "you win"
        
choices = get_choices()
result = check_win(choices["player"],choices["computer"])
print(result)