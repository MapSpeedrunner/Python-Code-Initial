from random import choice

questions=["Why are you a dumbass?: ", "Why does school exist?: ",
           "Why is summer so hot?: ", "Why are you like this?: "]

question=choice(questions)
answer=input(question).strip().lower()
while answer!="just because":
    answer=input("why?: ").lower().strip()
    
print("Oh, I see mf")    
