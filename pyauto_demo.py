
import pyautogui
import pyperclip
import subprocess
import time
from pathlib import Path
from datetime import datetime
import sys

# -------------------------------
# CONFIGURATION
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"

WEATHER_URL = "https://wttr.in/Chennai?format=3"

today = datetime.now().strftime("%Y-%m-%d")
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

EXCEL_FILE = REPORT_DIR / f"daily_report_{today}.xlsx"
SCREENSHOT_FILE = REPORT_DIR / f"daily_report_{today}.png"

pyautogui.PAUSE = 1
pyautogui.FAILSAFE = True

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# -------------------------------
# HELPER FUNCTIONS
# -------------------------------

def wait_for_file(file_path, timeout=40):
    """Wait until the file is created and has content."""
    start = time.time()

    while time.time() - start < timeout:
        if file_path.exists() and file_path.stat().st_size > 0:
            return True

        time.sleep(1)

    return False


def copy_to_clipboard(text):
    pyperclip.copy(str(text))
    pyautogui.hotkey("ctrl", "v")


# -------------------------------
# STEP 1: OPEN CHROME GUEST MODE
# -------------------------------

def get_weather():

    print("Opening Chrome in Guest Mode...")

    subprocess.Popen(
        [
            "cmd", "/c", "start", "",
            "chrome", "--guest", WEATHER_URL
        ]
    )

    time.sleep(8)

    print("Loading Chennai weather...")

    # Navigate directly to the weather URL
    pyautogui.hotkey("ctrl", "l")
    copy_to_clipboard(WEATHER_URL)
    pyautogui.press("enter")

    time.sleep(8)

    # Select and copy actual webpage content
    pyautogui.click(500, 300)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "c")

    time.sleep(2)

    weather_data = pyperclip.paste().strip()

    if not weather_data or "Chennai:" not in weather_data:
        raise Exception(
            "Could not copy Chennai weather data. "
            "Check Chrome and the internet connection."
        )

    print("Weather data copied successfully:")
    print(weather_data)

    return weather_data


# -------------------------------
# STEP 2: OPEN EXCEL
# -------------------------------

def open_excel():

    print("Opening Microsoft Excel...")

    subprocess.Popen(
        ["cmd", "/c", "start", "", "excel"]
    )

    time.sleep(12)

    # Create a new workbook
    pyautogui.hotkey("ctrl", "n")
    time.sleep(5)


# -------------------------------
# STEP 3: ENTER REPORT DATA
# -------------------------------

def enter_excel_data(weather_data):

    print("Entering report data into Excel...")

    headers = [
        "Date",
        "Date and Time",
        "Source URL",
        "Weather Information",
        "Comment"
    ]

    row = [
        today,
        current_time,
        WEATHER_URL,
        weather_data,
        "Daily Chennai weather report generated using PyAutoGUI"
    ]

    # Tab-separated values paste into Excel cells
    excel_content = (
        "\t".join(headers)
        + "\n"
        + "\t".join(row)
    )

    pyperclip.copy(excel_content)

    pyautogui.click(300, 250)
    pyautogui.hotkey("ctrl", "v")

    time.sleep(3)

    # Format header row
    pyautogui.hotkey("ctrl", "home")
    pyautogui.hotkey("shift", "end")
    pyautogui.hotkey("ctrl", "b")

    # Adjust column widths
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("alt", "h")
    pyautogui.hotkey("o", "i")

    time.sleep(2)


# -------------------------------
# STEP 4: SAVE EXCEL FILE
# -------------------------------

def save_excel():

    print("Opening Excel Save As window...")

    # F12 opens Save As
    pyautogui.press("f12")
    time.sleep(5)

    # Enter the COMPLETE file path in the File name field.
    # In the standard Windows Save As dialog, this field
    # is normally focused when the dialog opens.
    full_path = str(EXCEL_FILE)

    pyautogui.hotkey("ctrl", "a")
    copy_to_clipboard(full_path)

    time.sleep(2)
    pyautogui.press("enter")

    print("Waiting for Excel to save the file...")

    time.sleep(3)

    # Handle a possible confirmation dialog
    if not EXCEL_FILE.exists():
        pyautogui.press("enter")
        time.sleep(3)

    if not wait_for_file(EXCEL_FILE, timeout=40):

        debug_image = REPORT_DIR / "save_as_debug.png"
        pyautogui.screenshot().save(str(debug_image))

        raise FileNotFoundError(
            f"Excel file was not saved: {EXCEL_FILE}\n"
            f"A screenshot of the current screen was saved to: "
            f"{debug_image}\n"
            "Check whether the Save As window is still open."
        )

    print("Excel file saved successfully:")
    print(EXCEL_FILE)


# -------------------------------
# STEP 5: SAVE SCREENSHOT
# -------------------------------

def save_screenshot():

    print("Saving desktop screenshot...")

    time.sleep(2)

    pyautogui.screenshot().save(str(SCREENSHOT_FILE))

    print("Screenshot saved:")
    print(SCREENSHOT_FILE)


# -------------------------------
# MAIN PROGRAM
# -------------------------------

def main():

    try:

        print("\n================================")
        print("       DAILY REPORT BOT")
        print("================================\n")

        weather_data = get_weather()

        open_excel()

        enter_excel_data(weather_data)

        save_excel()

        save_screenshot()

        print("\n================================")
        print("AUTOMATION COMPLETED SUCCESSFULLY!")
        print("================================")

        print(f"\nExcel Report: {EXCEL_FILE}")
        print(f"Screenshot: {SCREENSHOT_FILE}")

    except Exception as error:

        print("\nAUTOMATION FAILED!")
        print(f"Error: {error}")

        print("\nBot execution finished.")

        sys.exit(1)


if __name__ == "__main__":
    main()
