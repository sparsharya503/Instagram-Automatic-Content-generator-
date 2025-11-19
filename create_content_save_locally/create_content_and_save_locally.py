"""
Module to create content using a language model and save it locally.
"""
import pyautogui
import time
def create_content_and_save_locally(path, url_llm):
    """Create content to post on Instagram."""
    pyautogui.hotkey('ctrl', 't')
    time.sleep(2)
    pyautogui.write(url_llm)
    pyautogui.press('enter')
    time.sleep(5)
    pyautogui.write("Give me just one random idea for a funny meme for programmers.")
    pyautogui.press('enter')
    time.sleep(10)
    pyautogui.write("Now,I will ask you to generate a image in next prompt but before that just give me the name of the file snakecase no bold no extensions, only the name.")
    pyautogui.press('enter')
    time.sleep(10)
    for _ in range(2):
        pyautogui.hotkey('shift','tab')
    pyautogui.press('enter')
    for _ in range(2):
        pyautogui.press('tab')
    pyautogui.write("Sure, Now generate a meme on this topic.")
    pyautogui.press('enter')
    time.sleep(20)
    pyautogui.moveTo(600,600)
    pyautogui.rightClick()
    pyautogui.press("down",presses = 2, interval = 0.2)
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.hotkey('ctrl','a')
    pyautogui.hotkey('ctrl','v')
    time.sleep(1)
    pyautogui.hotkey('ctrl','l')
    pyautogui.write(path)
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.press("enter")
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.press("escape")