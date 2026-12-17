import requests
from playwright.sync_api import sync_playwright
import os
import sys
import shutil
from pathlib import Path
import subprocess
import time

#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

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

def find_profile_location():
    #מקבלים את הבסיס לנתיב של התיקיית פרופיל

    if sys.platform == "win32":
        basePath = Path(os.environ["LOCALAPPDATA"])

    elif sys.platform.startswith("linux"):
        basePath = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))

    profilePath = basePath / "MoodleScraper" / "ChromeProfile"

    #יוצר את התיקיות אם הם לא קיימות
    profilePath.mkdir(parents=True, exist_ok=True)

    print("ok i made an profile directory at")
    return profilePath


def open_chrome(chromePath, profile):
    
    command = [
        chromePath,
        "--remote-debugging-port=9222",
        "--remote-debugging-address=127.0.0.1",
        f"--user-data-dir={profile}",
        "--no-first-run",
        "--no-default-browser-check",
        MOODLE_URL
    ]
    subprocess.Popen(command)

    time.sleep(1)

    #print("waiting for 5 seconds before we connecting via playwright")

    #g = 5

    #for i in range(5):
    #    print(g)
    #    time.sleep(1)
    #    g-=1


    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        print("ok we made it to:  " + page.title())
        page.get_by_text("Google").click()
        print("aight we on the login page letsgooo")
        #מחכים שניה
        page.wait_for_load_state("domcontentloaded")
        #עושה באנר כזה שיתחבר לבד
        page.evaluate("""
            const banner = document.createElement('div');
            banner.innerText = 'please log in to your google account the usual way(sorry but there is no way around it, but from now on everything will be automatic)';
            banner.style.cssText = 'position:fixed; top:0; left:0; right:0; background:green; padding:10px; z-index:9999; font-size:20px; text-align:center';
            document.body.prepend(banner);
        """)
        


    

chromePath = find_browser_location()
print(chromePath)
profile = find_profile_location()
print(profile)
print("ok now we will open chrome")
open_chrome(chromePath, profile)

