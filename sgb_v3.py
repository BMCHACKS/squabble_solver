# scrabble guess bot
from colored_text import out_colored_msg as ocm
import os

# Constants
WORD_LENGTH = 5
START_GUESSES = ["crane", "swift", "godly", "bumph"]

# Globals
green = ['_'] * WORD_LENGTH
yellow, red, yellow_tracker = [], [], []

def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def read_data(filename='flw3.txt') -> list:
    try:
        with open(filename, 'r') as file:
            words = [line.strip().split() for line in file]
        print(ocm(f"Words extracted: {format(len(words), ',')}", 'v'))
        return words
    except FileNotFoundError:
        print(ocm('[ERROR] Could not open word list file.', 'r'))
        return []

def take_input() -> str:
    global WORD_LENGTH
    print(f"Enter '{ocm('g', 'g')}' for correct position, '{ocm('y', 'y')}' for wrong position, and '{ocm('r', 'r')}' for not in word")
    return list(input("Enter: ")[:WORD_LENGTH])

def print_word_list(word_list, mode='a') -> None:
    count = 0
    if mode == 'a':
        guess_list = [
            [
                ''.join(
                    ocm(letter, 'g') if letter == green[i] else
                    ocm(letter, 'y') if letter in yellow else
                    letter
                    for i, letter in enumerate(word[0])
                ),
                int(word[1])
            ]
            for word in word_list
        ]
        guess_list.sort(key=lambda x: x[1], reverse=True)
        for word, _ in guess_list:
            print(word, end=' - ')
            count += 1
            if count == 20:
                print()
                count = 0
        print()
        print()
        if guess_list:
            print(ocm('Preferred word:', 'b'), guess_list[0][0])
        else:
            print(ocm("[ERROR] No guesses to display.", 'r'))
    else:
        for word in word_list:
            print(ocm(word, 'v'), end=' - ')
            count += 1
            if count == 20:
                print()
                count = 0
    print("\n")

def reset_state():
    global WORD_LENGTH
    global green, yellow, red, yellow_tracker
    clear_screen()
    green = ['_'] * WORD_LENGTH
    yellow, red, yellow_tracker = [], [], []
    print(ocm("[NOTE] Game state reset.", 'v'))

def filter_words(word_list):
    assumed = []
    current_green_count = sum(1 for g in green if g != '_')

    for word, freq in word_list:
        is_red, is_yellow = False, True
        green_match_count, yellow_found = 0, []

        # RED and YELLOW filtering
        for ch in word:
            if ch in red:
                is_red = True
                break
            if ch in yellow:
                yellow_found.append(ch)

        if any(y not in yellow_found for y in yellow):
            is_yellow = False

        # GREEN match
        for i, g in enumerate(green):
            if g != '_' and word[i] == g:
                green_match_count += 1

        # RED cleanup
        for y in yellow + green:
            while y in red:
                red.remove(y)

        # Yellow tracker filtering
        same_pos = any(word[i] == prev[i] != '_' for prev in yellow_tracker for i in range(WORD_LENGTH))

        if (
            not is_red and
            is_yellow and
            not same_pos and
            green_match_count == current_green_count
        ):
            assumed.append([word, freq])

    return assumed

def update_colours(picked_word, feedback):
    temp = ""
    yellow_pos_record = ['_'] * WORD_LENGTH

    for i in range(WORD_LENGTH):
        char = picked_word[i]
        if feedback[i] == 'g':
            green[i] = char
            temp += ocm(char, 'g')
        elif feedback[i] == 'y':
            green[i] = '_'
            if char not in yellow:
                yellow.append(char)
            yellow_pos_record[i] = char
            temp += ocm(char, 'y')
        else:
            green[i] = '_'
            if char not in red:
                red.append(char)
            temp += ocm(char, 'r')

    yellow_tracker.append(yellow_pos_record)
    return temp

# Initialisation
all_words = read_data()
print(ocm('Pick one of these words..', 'b'))
print_word_list(START_GUESSES, mode='b')

# Main loop
while True:
    picked_word = input("Enter the picked word: ").strip().lower()
    if picked_word == '000':
        reset_state()
        continue

    feedback = take_input()
    visual_word = update_colours(picked_word, feedback)
    clear_screen()
    print(f"The current word is: {visual_word}")

    filtered = filter_words(all_words)
    print_word_list(filtered, 'a')

    try:
        print(ocm(f"Words found: {len(filtered)}", 'b'))
        if filtered:
            prob = round(100 / len(filtered), 2)
            print(f"Probability of guess in list: {ocm(str(prob), 'b')}%")
    except ZeroDivisionError:
        print(ocm("[NOTE] No Words Found", 'r'))