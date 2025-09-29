# Auto-spotify-pauser

This Python script automatically pauses your Spotify music when a video is playing and resumes it when the video stops. It's a simple tool to prevent audio from different sources from playing at the same time, giving you a seamless listening experience.

---

### **Prerequisites**

You'll need **Python 3** to run this script. Make sure it's installed on your system before you begin.

---

### **Installation**

1.  **Dependencies**: The script uses a few libraries. Your repository already includes a `requirements.txt` file.
2.  Open your terminal or command prompt, navigate to the folder where you have the files, and run the following command to install everything:
    ```bash
    pip install -r requirements.txt
    ```

---

### **How to Use**

1.  Open your terminal or command prompt.
2.  Navigate to the directory containing your files.
3.  Run the script with this command:
    ```bash
    python script.py
    ```

The script will now run in the background. To stop it, simply go back to the terminal where it's running and press **`Ctrl+C`**.

---

### **How to Run on Startup**

To automatically run this script when you log in, follow the instructions for windows.

#### **On Windows**

1.  Press the **Windows key + R** to open the Run dialog.
2.  Type `shell:startup` and press Enter. This will open your Startup folder.
3.  Right-click in the folder, select **New > Shortcut**.
4.  For the item's location, enter the full path to your Python executable and the script. For example:
    ```
    C:\path\to\your\python.exe C:\path\to\your\project\script.py
    ```
5.  Click **Next**, give it a name like "Auto-spotify-pauser," and click **Finish**.
