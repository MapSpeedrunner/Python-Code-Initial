films={
    "Bahubali":[3,5],
    "Manjummel Boys":[18,5],
    "Tillu 2":[15,5],
    "Leo":[12,5]
    }
while True:
   choice=input("What film do you want to watch?").strip().title()
   if choice in films:
       age=int(input("How old are you?").strip())
       if age>=films[choice][0]:
           if films[choice][1]>0:
               num_seats=films[choice][1]-1
               if num_seats>0:
                   print("Enjoy the film!")
                   films[choice][1]=films[choice][1]-1
               else:
                   print("Sorry, we are sold out")
       else:
           print("You are too young to enjoy the film")
   else: 
    print("We don't have that film")
       
