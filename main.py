# Building a program that converts text to Morse Code

morse_code_alphabet = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',   'E': '.',
    'F': '..-.',  'G': '--.',   'H': '....',  'I': '..',    'J': '.---',
    'K': '-.-',   'L': '.-..',  'M': '--',    'N': '-.',    'O': '---',
    'P': '.--.',  'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',  'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-',   ',': '--..--',   '?': '..--..',   "'": '.----.',
    '!': '-.-.--',   '/': '-..-.',    '(': '-.--.',    ')': '-.--.-',
    '&': '.-...',    ':': '---...',   ';': '-.-.-.',   '=': '-...-',
    '+': '.-.-.',    '-': '-....-',   '_': '..--.-',   '"': '.-..-.',
    '$': '...-..-',  '@': '.--.-.'
}

is_game_over = False

def convert_to_morse(text):
    to_convert = list(text)
    morse_message = ""
    for n in to_convert:
        if n == " ":
            morse_message += " "
        else:
            morse_message += morse_code_alphabet[n]
    return morse_message

while not is_game_over:
    message = input("What is your message? ") #code red incoming intruders
    print(convert_to_morse(message.upper()))

    if input("Continue Encoding? y/n. ")  == "n":
        is_game_over = True



