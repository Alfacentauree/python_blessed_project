from blessed import Terminal
import time

term = Terminal()

def run_todo():
    tasks = [] # List of dicts: {'text': str, 'time': str}
    selected = 0

    def get_time():
        return time.strftime("%I:%M %p")

    def draw_screen():
        # Only clear once per redraw
        print(term.clear)
        
        # 1. Header
        header = "📋 PYTHON BLESSED TODO"
        print(term.move_y(1) + term.center(term.bold + term.cyan + header + term.normal))
        print(term.move_y(2) + term.center(term.dim + "-" * 30 + term.normal))

        # 2. Render List
        list_start_y = 4
        if not tasks:
            print(term.move_y(list_start_y) + term.center(term.italic + "No tasks yet. Press 'a' to add!" + term.normal))
        else:
            for i, task in enumerate(tasks):
                # Cursor Indicator (Dot ●)
                cursor = term.bold + term.cyan + " ● " + term.normal if i == selected else "   "
                
                # Style for selected item
                text_style = term.on_black + term.white if i == selected else term.normal
                
                # Task Text and Time
                line = f"{cursor}{text_style}{task['text']:<40} {term.dim}[{task['time']}]{term.normal}"
                
                # Print each task line
                print(term.move(list_start_y + i, 2) + line)

        # 3. Footer / Instructions
        footer = f"{term.bold}A{term.normal}:Add | {term.bold}E{term.normal}:Edit | {term.bold}D{term.normal}:Delete | {term.bold}Q{term.normal}:Quit"
        print(term.move_y(term.height - 2) + term.center(footer))

    print(term.enter_fullscreen)
    print(term.hide_cursor)

    # Initial Draw
    draw_screen()

    with term.cbreak():
        while True:
            # Wait for key without timeout (stops the constant refreshing)
            key = term.inkey()

            if key == 'q' or (key and key.code == term.KEY_ESCAPE):
                break
            
            # Navigation
            elif key and key.code == term.KEY_DOWN:
                if tasks:
                    selected = (selected + 1) % len(tasks)
            elif key and key.code == term.KEY_UP:
                if tasks:
                    selected = (selected - 1) % len(tasks)
            
            # ADD TASK
            elif key == 'a':
                print(term.move_y(term.height - 4) + term.clear_eol + "New Task: ", end="", flush=True)
                print(term.normal_cursor, end="")
                new_text = ""
                while True:
                    k = term.inkey()
                    if k.code == term.KEY_ENTER: break
                    elif k.code in (term.KEY_BACKSPACE, term.KEY_DELETE):
                        new_text = new_text[:-1]
                        print("\b \b", end="", flush=True)
                    elif not k.is_sequence:
                        new_text += k
                        print(k, end="", flush=True)
                
                if new_text.strip():
                    tasks.append({'text': new_text.strip(), 'time': get_time()})
                print(term.hide_cursor, end="")

            # DELETE TASK
            elif key == 'd' or key.code == term.KEY_ENTER:
                if tasks:
                    tasks.pop(selected)
                    if selected >= len(tasks) and selected > 0:
                        selected -= 1

            # EDIT TASK
            elif key == 'e':
                if tasks:
                    current = tasks[selected]['text']
                    print(term.move_y(term.height - 4) + term.clear_eol + f"Edit: ", end="", flush=True)
                    print(term.normal_cursor, end="")
                    edit_text = ""
                    while True:
                        k = term.inkey()
                        if k.code == term.KEY_ENTER: break
                        elif k.code in (term.KEY_BACKSPACE, term.KEY_DELETE):
                            edit_text = edit_text[:-1]
                            print("\b \b", end="", flush=True)
                        elif not k.is_sequence:
                            edit_text += k
                            print(k, end="", flush=True)
                    
                    if edit_text.strip():
                        tasks[selected]['text'] = edit_text.strip()
                        tasks[selected]['time'] = get_time()
                    print(term.hide_cursor, end="")

            # Redraw ONLY when a key is pressed
            draw_screen()

    print(term.exit_fullscreen)
    print(term.normal_cursor)

if __name__ == "__main__":
    run_todo()
