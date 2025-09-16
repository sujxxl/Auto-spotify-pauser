# Spotify Media Controller

This Python script automatically pauses your Spotify music when a video is playing and resumes it when the video stops. It's a simple tool to prevent audio from different sources from playing at the same time, giving you a seamless listening experience.

---

### **Prerequisites**

You'll need **Python 3** to run this script. Make sure it's installed on your system before you begin.

---

### **Installation**

1.  **Save the script.** Copy the code provided below and save it as a file named `spotify_controller.py`.
2.  **Install the dependencies.** This script uses a few libraries, which you can install using `pip`. The easiest way is to create a `requirements.txt` file.
    - Create a new file called **`requirements.txt`** and add these lines:
      ```
      psutil
      pyautogui
      pygetwindow
      pywinauto
      ```
    - Open your terminal or command prompt, navigate to the folder where you saved the files, and run the following command:
      ```bash
      pip install -r requirements.txt
      ```

---

### **How to Use**

1.  Open your terminal or command prompt.
2.  Navigate to the directory containing your `spotify_controller.py` file.
3.  Run the script with this command:
    ```bash
    python spotify_controller.py
    ```

The script will now run in the background. To stop it, simply go back to the terminal where it's running and press **`Ctrl+C`**.

---

### **The Code (`spotify_controller.py`)**

```python
import psutil
import pyautogui
import time
import pygetwindow as gw
from pywinauto import Desktop

# A list of process names for common video players and browsers
VIDEO_PLAYERS = ['vlc', 'mpv', 'potplayer', 'mplayer', 'wmplayer']
BROWSERS = ['chrome', 'firefox', 'msedge', 'brave', 'opera']

# Keywords in window titles that indicate a video is playing
TITLES = ['youtube', 'udemy',]

# Function to get the active window's process name and title
def get_active_process_info():
    try:
        active_window = gw.getActiveWindow()
        if active_window:
            window_title = active_window.title.lower()
            app = Desktop(backend='uia').window(handle=active_window._hWnd)
            process_id = app.process_id()
            process = psutil.Process(process_id)
            process_name = process.name().lower()
            return process_name, window_title
    except Exception as e:
        print(f"Error getting active process info: {e}")
    return None, None

# Function to check if a video is playing based on the active window
def is_video_playing():
    process_name, window_title = get_active_process_info()
    if process_name:
        # Check if the process is a known video player or a browser with a video-related title
        if any(player in process_name for player in VIDEO_PLAYERS):
            return True
        if any(browser in process_name for browser in BROWSERS):
            for title in TITLES:
                if title in window_title:
                    return True
    return False

# Function to pause or play Spotify by simulating a media key press
def control_spotify(action):
    pyautogui.press('playpause')

# Main loop to check for video playback and control Spotify
def main():
    spotify_paused = False
    while True:
        if is_video_playing():
            if not spotify_paused:
                control_spotify('pause')
                spotify_paused = True
                print("Paused Spotify")
        else:
            if spotify_paused:
                control_spotify('play')
                spotify_paused = False
                print("Resumed Spotify")
        time.sleep(0.1)

if __name__ == "__main__":
    main()
```
