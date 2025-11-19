"""
Using PyAutoGUI to automate redundant tasks like posting content on social media platforms.

We perform various operations such as opening apps, typing text and navigating through interfaces.
Identifying objects on the screen can be done using image recognition features of PyAutoGUI.
List of various pyautogui functions used:
- pyautogui.hotkey(): To open applications or perform keyboard shortcuts.
- pyautogui.write(): To type text into input fields.
"""

import time
import pyautogui
from dotenv import load_dotenv
import os
from instagram.open_instagram import open_instagram
from create_content_save_locally.create_content_and_save_locally import create_content_and_save_locally
from instagram.post_local_content_to_instagram import post_local_content_to_instagram
load_dotenv()

if __name__ == "__main__":
    url_instagram = os.getenv("url_instagram")
    open_instagram(url_instagram)
    path = os.getenv("Path_Data")
    url_llm = os.getenv("url_llm")
    create_content_and_save_locally(path,url_llm)
    post_local_content_to_instagram(path)