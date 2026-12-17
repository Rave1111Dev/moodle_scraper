import requests
import playwright
import os
import sys
import shutil
from pathlib import Path

MOODLE_URL = "moodle.cyber.org.il"

KEY_WORDS_FOR_CHROME_APP = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]

path = None

def find_browser_location():

    #אני עושה פה מלא הערות כדי לוודא שאני באמת מבין פה את הקוד וזה לא סתם העתק הדבק
    if sys.platform == "win32":
        #work just if u on windows🥀
        import winreg
        print("emmm u on windows")
        #זה טיפה מסובך אז
        #bear with me

        #  כרום יכול להיות מותקן למשתמש ספציפי או לכולם אז בודקים 2 פעמים
        #  זה נתיב שבודק איפה הקובץ כרום
        registry_keys = [
            (winreg.HKEY_CURRENT_USER,
             r"Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),

            (winreg.HKEY_LOCAL_MACHINE,
             r"Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
        ]

        #לואוקי בודק כל מיקום שמצאנו
        #אם מצאנו שם את הכרום אז הוריי
        #אם לא מצאנו ויש או אס ארור אז חוזרים ומנסים עם הזה הבא
        for root, key in registry_keys:
            try:
                with winreg.OpenKey(root, key) as reggy:
                    path = winreg.QueryValue(reggy, None)
                    if Path(path).is_file():
                        print("we found the chrome file at:")
                        return path
            except OSError:
                continue


    elif sys.platform.startswith("linux"):
        print("alright so u on linux")
        for key_word in KEY_WORDS_FOR_CHROME_APP:
            path = shutil.which(key_word)
            if path:
                print("aight i found the chrome at:")
                return path
    if path == None:
        print("couldnt found the chrome here ):")


print(find_browser_location())