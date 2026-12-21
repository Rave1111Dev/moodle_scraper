***זה מיועד לאינטרפייס של מגשימים (moodle.cyber.org.il)***
***יש מצב שיהיו כמה באגים וכזה אבל זה אמור להיות די יציב***


# Moodle Scraper

A Python tool that automatically collects course information and Google Drive links from Moodle.

The goal is to make it easier to find course materials without manually opening every course and section.

## Features

- **Google Login:** Opens Google login through Chrome.
- **Course Extraction:** Retrieves your enrolled Moodle courses.
- **Section Extraction:** Collects course sections and their information.
- **Activity Extraction:** Retrieves activities and their URLs.
- **Google Drive Links:** Searches activity pages for Google Drive links.
- **Text Output:** Saves the collected information into a text file.

## Download

You can download the latest Windows executable from the [Releases page](https://github.com/Rave1111Dev/moodle_scraper/releases/latest).

Download `moodle_scraper.exe` from the latest release.

## Requirements

- Windows
- Google Chrome
- Access to Moodle (`moodle.cyber.org.il`)
- An account that can log in to Moodle through Google

You do not need to install Python or the Python libraries to run the executable.

## How to Use

1. Download `moodle_scraper.exe` from the [latest release](https://github.com/Rave1111Dev/moodle_scraper/releases/latest).
2. Make sure Google Chrome is installed.
3. Run `moodle_scraper.exe`.
4. Chrome will open automatically.
5. Log in to Moodle using your Google account when prompted.
6. Wait while Moodle Scraper collects your course information and links.
7. When the process finishes, you can close the Chrome window and the program.

## Output

The scraper saves the results in:

```text
%LOCALAPPDATA%\MoodleScraper\output\ScrapedContent.txt
```

The output includes course names, course sections, activities, and Google Drive links found on activity pages.

## Building from Source

If you want to run or modify the Python source code:

Install the dependencies:

```bash
py -m pip install requests playwright beautifulsoup4 python-bidi
```

Install PyInstaller if you want to build an executable:

```bash
py -m pip install pyinstaller
```

Build the executable:

```bash
py -m PyInstaller --onefile --console --collect-all playwright moodle_scraper.py
```

The executable will be created inside the `dist` directory.

## Notes

- Google Chrome must be installed separately.
- The scraper uses a separate Chrome profile for its automation.
- You may need to log in to Google the first time you run it.
- The scraper currently searches for Google Drive links on activity pages. Not every Moodle resource necessarily contains a direct Drive link.
- This project is currently in its first release, so bugs may occur.

## Feedback and Issues

Found a bug or have an idea for improvement?

Feel free to open an issue in this repository.

---

Made with Python.
