vowels=0
consonants=0
for x_letter in "Hello":
    if x_letter.lower() in "aeiou":
        vowels=vowels+1
    elif x_letter == " ":
        pass
    else:
        consonants=consonants+1
print("There are {} vowels".format(vowels))
print("There are {} consonanats".format(vowels))


