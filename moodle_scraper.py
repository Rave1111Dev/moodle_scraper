import requests
from playwright.sync_api import sync_playwright
import os
import sys
import shutil
from pathlib import Path
import subprocess
import time
import json
from bs4 import BeautifulSoup   

#מתקן את העברית
from bidi.algorithm import get_display



MOODLE_URL = "moodle.cyber.org.il"

MOODLE_COURSES_URL = "https://moodle.cyber.org.il/my/courses.php"

KEY_WORDS_FOR_CHROME_APP = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]

JSON_NAME_OF_THE_COURSES_LOADER = "block_myoverview_get_enrolled_courses_by_timeline_classification"


def print_and_add_ts_to_the_text_file(text):
    print(text)
    output_dir = get_base_path()
    file_path = output_dir / "ScrapedContent.txt"
    with open(file_path, "a", encoding="utf-8") as file:
        file.write(get_display(text))
        file.write("\n")

def get_base_path():
    if sys.platform == "win32":
        basePath = Path(os.environ["LOCALAPPDATA"])

    elif sys.platform.startswith("linux"):
        basePath = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))

    output_dir = basePath / "MoodleScraper" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir

    

def find_browser_location():
    
    path = None
    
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
    if path is None:
        print("couldnt found the chrome here ):")
        return None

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



    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        page.get_by_text("Google").click()
        print("aight we on the login page letsgooo")
        #מחכים שניה
        page.wait_for_load_state("domcontentloaded")
        #עושה באנר כזה שיתחבר לבד
        page.evaluate("""
            const banner = document.createElement('div');
            banner.id = 'toturial banner';
            banner.innerText = 'please log in to your google account the usual way(sorry but there is no way around it, but from now on everything will be automatic)';
            banner.style.cssText = 'position:fixed; top:0; left:0; right:0; background:green; padding:10px; z-index:9999; font-size:20px; text-align:center';
            document.body.prepend(banner);
        """)
        #מעביר אותך לחכות לג'ייסון בולשיט
        page.wait_for_url("**/my/courses.php")
        page.evaluate("""
            const banner = document.getElementById('toturial banner');
            if (banner) banner.remove();
        """)
        page.wait_for_load_state("networkidle")
        print("ok we logged in let the party begin fr")
        #get_the_courses_names_and_stuff(page)
        get_the_courses_names_and_stuff(page, context.cookies())
        #cookies = context.cookies()
        #scrapeTS(cookies, page)



class Course:
    def __init__(self, number_in_order, id, name, url_to_him, progress, category):
        self.number_in_order = number_in_order
        self.id = id
        self.name = name
        self.url_to_him = url_to_him
        self.progress = progress
        self.category = category

    def print_course_content(self):
        print_and_add_ts_to_the_text_file("________________________________")
        print_and_add_ts_to_the_text_file(f"course number {self.number_in_order}: ")
        print_and_add_ts_to_the_text_file(get_display(f"{self.name}"))
        print_and_add_ts_to_the_text_file(f"his ID is- {self.id}")
        print_and_add_ts_to_the_text_file(f"so ofcourse the link to him is- {self.url_to_him}")
        print_and_add_ts_to_the_text_file(get_display(f"he's in {self.category}"))
        print_and_add_ts_to_the_text_file(f"and u completed {self.progress}% of him")
        print_and_add_ts_to_the_text_file("________________________________")


        



#ברור שהם היו חייבים לעשות את זה קשה, אז לכן צריך גם לבדוק JSON בולשיט לפני הכניסה לאתר כדי להשיג את הקורסים
def get_the_courses_names_and_stuff(page, cookies):
    print("aight lets get the courses names")
    sesskey = page.evaluate("M.cfg.sesskey")

    Session = requests.session()

    for cookie in cookies:
            Session.cookies.set(cookie["name"], cookie["value"], domain=cookie["domain"], path=cookie["path"]
        )


    #פרמטרים ושיט כדי להשיג את השם של הרשימת קורסים
    parameters = {"sesskey": f"{sesskey}", "info": "block_myoverview_get_enrolled_courses_by_timeline_classification"}

    #ספרייה וספרייה בתוך רשימה זה קרייזי
    another_info_for_the_request = [{"index": 0, "methodname": "block_myoverview_get_enrolled_courses_by_timeline_classification",
        "args": {
            "classification": "all",
            "customfields": "[]",
            "limit": 0,
            "offset": 0,
            "sort": "fullname"
            }
        }                
   ]

    response = Session.post("https://moodle.cyber.org.il/lib/ajax/service.php", params=parameters, json=another_info_for_the_request)
    data = response.json()

    data_fr = json.loads(data[0]["data"])

    courses = data_fr["response"]["courses"]

    #זה יעני מספר קורס, ואז- איידי, שם, קישור אליו, כמה התקדמת בו, קטגוריה

    Courses_Objects = []
    i = 0

    for course_data in courses:
        Courses_Objects.append(Course(i+1, course_data["id"], course_data["fullname"], course_data["viewurl"], course_data["progress"], course_data["coursecategory"]))
        Courses_Objects[i].print_course_content()
        i+=1

    for i in range(len(Courses_Objects)):
        get_the_lessons_names_and_stuff(get_display(Courses_Objects[i].name), Session, (Courses_Objects[i].url_to_him), Courses_Objects[i].id, page)

class Section:
    def __init__(self, section_id, section_name, section_url):
        self.section_id = section_id
        self.section_name = section_name
        self.section_url = section_url
    def print_section_content(self):
        print_and_add_ts_to_the_text_file("________________________________")
        print_and_add_ts_to_the_text_file(f"the public section ID {self.section_id}: ")
        print_and_add_ts_to_the_text_file(get_display(f"{self.section_name}"))
        print_and_add_ts_to_the_text_file(f"and the the link to him is- {self.section_url}")
        print_and_add_ts_to_the_text_file("________________________________")

def get_the_lessons_names_and_stuff(name, session, course_url, course_id, page):
    print(f"ok im entering {name}")
    response = session.get(course_url)
    soup = BeautifulSoup(response.text, "html.parser")

    sections = soup.select("div[data-for='section'][data-sectionid]")
    section_objects = []
    i = 0
    print(f"this course has {len(sections)} sections")
    for section in sections:
        link = section.select_one("a.card-title")
        if link:      
            section_name = link.get_text(strip=True)
            section_url = link["href"]
            section_id = section["data-id"]
            section_objects.append(Section(section_id, section_name, section_url))
            section_objects[i].print_section_content()
            get_activities_from_lesson_and_stuff(session, course_id, section_id, page)
            i+=1
    


def get_activities_from_lesson_and_stuff(session, course_id, lesson_id, page):
    print("lets get this lesson content! ")
    sesskey = page.evaluate("M.cfg.sesskey")
    paraneters_for_request = {"sesskey": sesskey, "info": "format_flexsections_get_section_content"}
    another_info_for_the_request = [{"index": 0, "methodname": "format_flexsections_get_section_content", "args": {"courseid": str(course_id), "sectionid": str(lesson_id)}}]
    response = session.post("https://moodle.cyber.org.il/lib/ajax/service.php", params=paraneters_for_request, json=another_info_for_the_request)
    result = response.json()
    lesson_data = json.loads(result[0]["data"]["data"])
    activities = lesson_data["cmlist"]["cms"]
    print_and_add_ts_to_the_text_file("alright i got the activities: ")
    print_and_add_ts_to_the_text_file("________________________________")
    for activity in  activities:
        cm = activity["cmitem"]
        info = cm["cmformat"]

        name = info["activityname"]
        activity_type = cm["module"]
        url = info["url"]

        print_and_add_ts_to_the_text_file(get_display(name))
        print_and_add_ts_to_the_text_file(f"its a {activity_type}")
        print_and_add_ts_to_the_text_file(f"and his url is-   {url}")
        print_and_add_ts_to_the_text_file("\n")
        print_and_add_ts_to_the_text_file("anddd the content in the url is: ")
        print_and_add_ts_to_the_text_file("-----------")
        if activity_type != "quiz":
            get_the_actual_url_to_the_content(session, url)
        else:
            print_and_add_ts_to_the_text_file("its a quiz bro its in the website")
        print_and_add_ts_to_the_text_file("-----------")
    print_and_add_ts_to_the_text_file("________________________________")


def get_the_actual_url_to_the_content(session, url):
    content_of_the_page = session.get(url)
    soup = BeautifulSoup(content_of_the_page.text, "html.parser")

    all_the_urls_in_the_page = soup.find_all("a", href=True)

    #href זה יעני לינק בhtml

    worthy_links = []

    for a in all_the_urls_in_the_page:
        if "drive.google.com" in str(a['href']):
            worthy_links.append(a)
    for link in worthy_links:
        print_and_add_ts_to_the_text_file(get_display(f"title of the link: {link.get_text(strip=True)}"))
        print_and_add_ts_to_the_text_file(f"the actual url is: {link['href']}")
    if not worthy_links:
        print_and_add_ts_to_the_text_file("sorry i didnt find any worthy links(there arent any links to homework/lesson content)")



def main():
    chromePath = find_browser_location()
    if not chromePath:
        print("Chrome was not found. Please install Google Chrome.")
        input("Press Enter to exit...")
        return
    print(chromePath)   
    profile = find_profile_location()
    print(profile)
    print("ok now we will open chrome and start scraping!")
    open_chrome(chromePath, profile)
    print_and_add_ts_to_the_text_file("DONE!")
    print(f"i saved the output in {get_base_path()}/ScrapedContent.txt")
    print("u can close the chrome window now")
    input("alright press any key (and than enter) to exit")


if __name__ == "__main__":
    main()


