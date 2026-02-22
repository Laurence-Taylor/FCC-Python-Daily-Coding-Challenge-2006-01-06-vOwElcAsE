def vowel_case(s):
    # store vowels in a Set
    vowels = ('aeiou')
    # Lowercase all the tring
    s = list(s.lower())
    # pointer to position in the list
    cont = 0
    # iterate over each character
    for caracter in s:
        # if is a vowel then change to uppercase
        if caracter in vowels:
            s[cont] = caracter.upper()
        # move pointer
        cont += 1
    # turn the list go back to a string
    s = "".join(s)
    # return result
    return s

if __name__ == '__main__':
    print(vowel_case("vowelcase"))
    print()
    print(vowel_case("HELLO, world!"))