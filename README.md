# NoSleep - Windows Sleep Prevention Application

A lightweight Python application that prevents your Windows computer from going to sleep and keeps the monitor from turning off while running.

## Features

- ✅ Prevents system from entering sleep mode
- ✅ Keeps monitor from turning off
- ✅ System tray icon for easy management
- ✅ Click menu to exit cleanly
- ✅ Automatically restores normal sleep behavior when closed

## Installation

1. Install Python 3.7+ from [python.org](https://www.python.org)
2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python no_sleep.py
```

Once running:
- A system tray icon will appear (look for "NO SLEEP" in your system tray)
- Right-click the icon to see options
- Click "Exit" to quit and restore normal sleep behavior
- Closing the app window will also stop the sleep prevention

## How It Works

The application uses Windows API calls (`SetThreadExecutionState`) to:
- `ES_SYSTEM_REQUIRED`: Prevents the system from entering sleep mode
- `ES_DISPLAY_REQUIRED`: Prevents the monitor from turning off
- Runs in the background with a system tray icon
- Checks every 30 seconds to maintain the wake state

## Requirements

- Windows 10/11
- Python 3.7+
- pystray (system tray functionality)
- Pillow (image processing for icon)

## Building a Standalone Executable

To create a standalone .exe file (optional):

```bash
python -m pip install pyinstaller
pyinstaller --onefile --windowed no_sleep.py
```

The executable will be in the `dist/` folder.
# NoSleepPython
