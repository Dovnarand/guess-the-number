import random
attempts = 0
levels = {
    "легко": (30, 100),
    "нормально": (20, 1000),
    "сложно": (25, 10000)
}

clojnost = input("сложность: ").strip()

while clojnost not in levels:
     print("Неверная сложность")
     clojnost = input("попробуй ещё раз ")

max_attempts, max_number = levels[clojnost]

a = random.randint(1, max_number)
print("угадай число от 1 до ", max_number)
print("попыток", max_attempts)

while True:
     try:
          otvet = int(input("угадай число: "))
          break
     except:
          print("нужно ввести число!")

while otvet != a and attempts < max_attempts:
 if otvet > a:
        print("меньше")
 elif otvet < a:
        print("больше")

 attempts += 1

 print("осталось попыток: ", max_attempts - attempts)

 while True:
     try:
          otvet = int(input("попробуй ещё раз: "))
          break
     except:
          print("нужно ввести число!")

if otvet == a:
    print("победа!")
    print("число было: ", a)
    print("попыток:", attempts)
else:
    print("проигрыш")
    print("число было: ", a)