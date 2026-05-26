import random
import json
try:
    with open("scores.json", "r") as f:
        names = json.load(f)
except:
    names = {}

def choose_level():

    levels = {
        "легко": (15, 100),
        "нормально":(15, 1000),
        "сложно":(10, 10000)
    }
    while True:
       clojnost = input(" выбери сложность:  легко, нормально, сложно ").strip().lower()
    
       if clojnost in levels:
           return levels[clojnost]
    
       print("неверная сложность")

def get_number(message):
    while True:
        try:
            number = int(input(message))
            return number
        except:
            print("нужно ввести число!")
            
def play_game():

    attempts = 0
    
    max_attempts, max_numbers = choose_level()
    
    secret_number = random.randint(1, max_numbers)
    
    print("угадай число от 1 до ", max_numbers)
    print("попыток ", max_attempts)
    
    otvet = get_number("угадай число: ")
    
    while otvet != secret_number and attempts < max_attempts:
        if 1 <= abs(otvet - secret_number) <= 5:
            print("очень близко")

        if otvet < secret_number:
            print("больше ")
        
        elif otvet > secret_number:
            print("меньше ")
        
        attempts += 1
        
        print("осталось попыток: ", max_attempts - attempts)
        
        otvet = get_number("попробуй ещё раз")
        
      
    chet = 1600 - attempts * 100 
    
    
       
    if otvet == secret_number:
        print("победа!")
        print("число было: ", secret_number)
        print("попыток сделано: ", attempts )
        print("на сложности: от 1 до ", max_numbers)
        print("очков набрано: ", chet)
        
        name = input("как тебя зовут?").strip().lower()
        
        names[name] = chet
        best_name = max(names, key=names.get)
        
        print("лучший результат: ",max(names.values()) , best_name)                     
    
    else:
        print("проигрыш")
        print("число было: ", secret_number)
    
        
       
        
while True:
    play_game()
    
    with open("scores.json", "w") as f:
        json.dump(names, f)
    
    
    again = input("сыграть ещё раз?  ").strip().lower()
    
    if again != "да":
        print("пока!")
        break
    

