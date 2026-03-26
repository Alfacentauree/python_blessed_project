from blessed import Terminal

term = Terminal()

def run_explorer():
    print(term.enter_fullscreen)
    print(term.clear)
    # Style concatenation for compatibility
    header = "⌨️  Python Blessed Keyboard Explorer"
    print(term.bold + term.underline + term.cyan + header + term.normal)
    print("Press any key to see its code (Press 'q' or Esc to Exit)")
    print("-" * 40)

    with term.cbreak():
        # INITIALIZE with a dummy key object to avoid 'NoneType' error
        key = term.inkey(timeout=0.1) 
        
        while True:
            # Check for exit conditions SAFELY
            if key == 'q' or (key and key.code == term.KEY_ESCAPE):
                break
                
            # Wait for keypress
            key = term.inkey(timeout=5)
            
            if not key:
                # Still show something if no key is pressed
                with term.location(0, 5):
                    print(term.normal + "...waiting for input...")
                continue
                
            # Clear previous info and show new key details
            with term.location(0, 5):
                print(term.clear_eos)
                print(f"Key Pressed: {term.bold + term.green + repr(key) + term.normal}")
                
                # Safe check for key name and code
                key_name = key.name if (key and key.is_sequence) else 'Regular Key'
                key_code = str(key.code) if key else 'N/A'
                
                print(f"Key Name:    {term.bold + term.yellow + key_name + term.normal}")
                print(f"Key Code:    {term.bold + term.magenta + key_code + term.normal}")
                
            # Visual feedback box in center
            with term.location(term.width // 2, term.height // 2):
                # Using a safe representation for display
                display_char = str(key) if len(str(key)) > 0 else '?'
                box_content = f"  {display_char}  "
                print(term.on_blue + term.white + box_content + term.normal)

    print(term.exit_fullscreen)
    print(term.normal_cursor)

if __name__ == "__main__":
    run_explorer()
