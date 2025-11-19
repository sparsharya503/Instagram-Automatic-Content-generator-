"""
Module to open Instagram using pyautogui."""
import pyautogui
import time
def open_instagram(url_instagram):

    """Open Instagram using the Windows search feature."""
    pyautogui.hotkey('win', 's')
    time.sleep(1)
    pyautogui.write('chrome')
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(2)
    for _ in range(16):
        pyautogui.press('tab')
    pyautogui.press('enter')
    time.sleep(3)
    pyautogui.moveTo(800,500)
    pyautogui.click()
    time.sleep(2)
    pyautogui.hotkey('ctrl', 'l')
    pyautogui.write('https://www.instagram.com/')
    pyautogui.press('enter')
    time.sleep(3)
