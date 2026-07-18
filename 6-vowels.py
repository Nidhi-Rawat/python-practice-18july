char = input("Enter a character: ").lower().strip()

if(char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'):
    print(f"The character {char} is a vowel")
else:
    print(f"The character {char} is not a vowel")