import pyautogui
import time

def auto_type():



    print("Auto typer starting in 3 seconds... Move your mouse to stop.")
    print("Press Ctrl+C to stop the program.\n")
    
    time.sleep(3)  # Wait 3 seconds to give user time to position cursor
    
    try:
        while True:
            # Type the message
            pyautogui.write("I like touching kids")
            
            # Press enter
            pyautogui.press("enter")
            
            # Wait 0.1 seconds before next message
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n\nAuto typer stopped.")

if __name__ == "__main__":
    auto_type()
