import random
import time
from blessed import Terminal

term = Terminal()

def run_matrix():
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!@#$%^&*()"
    num_cols = term.width
    columns = [0] * num_cols
    
    print(term.enter_fullscreen)
    print(term.hide_cursor)
    print(term.clear)

    try:
        while True:
            for i in range(num_cols):
                if random.random() > 0.95 or columns[i] > 0:
                    char = random.choice(chars)
                    y = columns[i]
                    
                    if y < term.height:
                        with term.location(i, y):
                            # FIXED: Style concatenation
                            if random.random() > 0.8:
                                print(term.bold + term.green + char + term.normal)
                            else:
                                print(term.green + char + term.normal)
                        columns[i] += 1
                    else:
                        columns[i] = 0
                        with term.location(i, random.randint(0, term.height-1)):
                            print(" ")
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(term.exit_fullscreen)
        print(term.normal_cursor)

if __name__ == "__main__":
    run_matrix()
