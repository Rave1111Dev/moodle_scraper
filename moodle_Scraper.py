import requests

print("welcome to my scraper")



URL = "https://moodle.cyber.org.il/my/courses.php"

AFTER_LOGIN_URL = "https://moodle.cyber.org.il/auth/oauth2/login.php?id=1&wantsurl=https%3A%2F%2Fmoodle.cyber.org.il%2F&sesskey=iadfindMZR"

session = requests.Session()

page = session.get(AFTER_LOGIN_URL)

print(page.text)
