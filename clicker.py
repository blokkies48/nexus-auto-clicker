import pyautogui
import time

pyautogui.FAILSAFE = True
import os

BUTTONS = [
    "download_manually.png",
    "slow_download.png",
    "open_vortex.png"
]

CHROME_TASKBAR = "chrome_taskbar.png"

def clear_terminal():
    # For Windows
    if os.name == 'nt':
        os.system('cls')
    # For Linux and macOS
    else:
        os.system('clear')

def click_button(image, timeout=0.1):
    start = time.time()
    while time.time() - start < timeout:
        try:
            location = pyautogui.locateCenterOnScreen(
                image,
                confidence=0.65,
                grayscale=True
            )
        except pyautogui.ImageNotFoundException:
            location = None

        if location:
            # Make sure mouse is not already pressed
            pyautogui.mouseUp()

            # Move & click decisively
            pyautogui.moveTo(location.x, location.y, duration=0.3)
            time.sleep(0.1)
            pyautogui.click()

            print(f"✅ Clicked {image} at {location}")
            return True

        time.sleep(0.5)

    return False


print("Starting in 1 seconds...")
time.sleep(1)


location = pyautogui.locateCenterOnScreen(
    'continue.png',
    confidence=0.65,
    grayscale=True
)
print(location)

current_button = ''
while True:
    try:
        success = True
        count = 0
        fail_find_count = 0

        current_button = BUTTONS[count]
        while current_button != "":
            time.sleep(0.5)
            try:
                if not click_button(current_button):
                    success = False
                    raise Exception("No button found")
                fail_find_count = 0
            except:
                print("No button found: ", current_button)
                if fail_find_count > 3:
                    try:
                        click_button()
                    except:
                        pass
                    raise Exception("Image not on screen")
                fail_find_count += 1
                continue
            
            count += 1
            if count < len(BUTTONS):
                current_button = BUTTONS[count]

            if count > 2:
                current_button = ""
                success = True

        print("success", success)
        if success:
            print("Refocusing Chrome...")
            if click_button(CHROME_TASKBAR, timeout=5):
                time.sleep(0.1)
                print("Closing current tab...")
                pyautogui.hotkey("ctrl", "w")  # close active tab
            else:
                print("⚠ Could not refocus Chrome")


        print("Cycle complete, waiting...")
        time.sleep(0.1)
    except Exception as e:
        
        print(e)
        print("No button found trying again. Waiting 5 seconds.")
        time.sleep(5)
        clear_terminal()
