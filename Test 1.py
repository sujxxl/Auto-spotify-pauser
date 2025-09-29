import psutil
import pyautogui
import time
import pygetwindow as gw
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError # Import for error handling

# --- Constants (Remains the same) ---
VIDEO_PLAYERS = ['vlc', 'mpv', 'potplayer', 'mplayer', 'wmplayer']
BROWSERS = ['chrome', 'firefox', 'msedge', 'brave', 'opera']
TITLES = ['youtube', 'netflix', 'prime video', 'disney+', 'hulu', 'twitch', 'hotstar', 'zee5', 'mx player']

# --- Helper Functions (Remains the same) ---
def get_active_process_info():
    """Retrieves the process name and title of the currently active window."""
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
        pass
    return None, None

def is_video_playing():
    """Checks if the active window is a video player or a browser on a streaming site."""
    process_name, window_title = get_active_process_info()
    if process_name:
        if any(player in process_name for player in VIDEO_PLAYERS):
            return True
        if any(browser in process_name for browser in BROWSERS):
            for title in TITLES:
                if title in window_title:
                    return True
    return False

# --- FIXED Spotify Control Function ---
def control_spotify():
    """Finds the Spotify window and sends the 'playpause' keypress."""
    try:
        # Find the Spotify window using its title (usually 'Spotify')
        spotify_window = Desktop(backend='uia').window(title_re=".*Spotify.*")
        
        # Bring Spotify to the front briefly (not visible, just focused)
        # This is often needed for pywinauto to reliably send keystrokes
        spotify_window.set_focus()
        
        # Send the media key press directly to the Spotify window
        spotify_window.send_keys('{VK_MEDIA_PLAY_PAUSE}')
        return True
    except ElementNotFoundError:
        # Spotify is not running or the window title is unexpected
        # print("Spotify window not found.")
        return False
    except Exception as e:
        # print(f"Error controlling Spotify: {e}")
        return False

# --- Main Loop (Remains the same, but uses the new control_spotify) ---
def main():
    spotify_paused_by_script = False 
    print("Spotify-Video Manager Running...")

    while True:
        if is_video_playing():
            if not spotify_paused_by_script:
                if control_spotify(): # Call the new control function
                    spotify_paused_by_script = True
                    print("Paused Spotify")
        else:
            if spotify_paused_by_script:
                if control_spotify(): # Call the new control function
                    spotify_paused_by_script = False
                    print("Resumed Spotify")
        
        time.sleep(0.1)

if __name__ == "__main__":
    main()