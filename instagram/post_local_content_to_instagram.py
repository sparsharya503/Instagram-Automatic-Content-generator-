"""
Module to automate posting content to Instagram using pyautogui.
"""
import pyautogui
import time
def post_local_content_to_instagram(path):
    """Post the locally saved content to Instagram."""
    pyautogui.hotkey('ctrl','1')
    pyautogui.moveTo(150,800)
    pyautogui.click()
    time.sleep(2)
    pyautogui.press("enter")
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.hotkey('ctrl','l')
    pyautogui.write(path)
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.hotkey('ctrl','v')
    for _ in range(6):
        pyautogui.press("tab")
    pyautogui.hotkey('ctrl','v')
    pyautogui.press("down")
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.press("tab",presses=2, interval=0.2)
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.press("tab",presses=2, interval=0.2)
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.press("tab",presses=5, interval=0.2)
    pyautogui.write("#programming #memes #funny #coding #developer #tech #programmer #javascript #python #java #coder #linux #computerscience #100daysOfCode #codinglife #softwareengineer #devlife #programmers #Gemini")
    pyautogui.press("enter")
    for _ in range(3):
        pyautogui.hotkey('shift','tab')
    pyautogui.press("enter")
    time.sleep(5)