from blessed import Terminal
import time
import pyfiglet

term = Terminal()

def run_clock():
    print(term.enter_fullscreen)
    print(term.hide_cursor)
    
    # 'big' font is clearer than 'slant' for some terminals
    fig = pyfiglet.Figlet(font='big') 

    try:
        while True:
            # Get time and add extra space between numbers (12 : 30 : 15)
            current_time = time.strftime("%H  :  %M  :  %S")
            
            # Convert to BIG text
            big_time = fig.renderText(current_time)
            lines = big_time.split('\n')
            
            # Clear screen effectively
            print(term.clear)
            
            # Vertical center calculation
            start_y = (term.height - len(lines)) // 2
            
            for i, line in enumerate(lines):
                # Extra check for horizontal center
                start_x = (term.width - len(line)) // 2
                if start_x < 0: start_x = 0 # Prevent crash on small screens
                
                with term.location(start_x, start_y + i):
                    # Bold Cyan for high visibility
                    print(term.bold + term.cyan + line + term.normal)
            
            # Simple instruction at the bottom
            instr = "Press Ctrl+C to Exit"
            with term.location((term.width - len(instr)) // 2, term.height - 1):
                print(term.normal + term.white + instr + term.normal)
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print(term.exit_fullscreen)
        print(term.normal_cursor)

if __name__ == "__main__":
    run_clock()
