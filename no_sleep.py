import sys
import threading
import ctypes
import time
from datetime import datetime
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw
import atexit

class NoSleepApp:
    def __init__(self):
        self.running = True
        self.thread = None
        self.icon = None
        
    def create_icon_image(self):
        """Create a simple icon for the system tray."""
        size = 64
        image = Image.new('RGB', (size, size), color='white')
        draw = ImageDraw.Draw(image)
        
        # Draw a circle with a moon symbol inside
        draw.ellipse([2, 2, size-2, size-2], fill='#4CAF50', outline='#2E7D32', width=2)
        draw.text((16, 20), "NO\nSLEEP", fill='white', font=None)
        
        return image
    
    def prevent_sleep(self):
        """Prevent system from going to sleep while running."""
        ES_CONTINUOUS = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        ES_DISPLAY_REQUIRED = 0x00000002
        
        while self.running:
            # Call SetThreadExecutionState to prevent sleep/monitor off
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )
            time.sleep(30)  # Check every 30 seconds
    
    def on_quit(self, icon, item):
        """Handle quit action."""
        self.running = False
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=2)
        icon.stop()
    
    def on_about(self, icon, item):
        """Handle about action."""
        pass
    
    def setup_icon(self):
        """Set up the system tray icon."""
        image = self.create_icon_image()
        menu = Menu(
            MenuItem('About', self.on_about),
            MenuItem('Exit', self.on_quit)
        )
        
        self.icon = Icon(
            name='NoSleep',
            icon=image,
            title='NoSleep - Preventing sleep mode',
            menu=menu
        )
    
    def run(self):
        """Run the application."""
        print("[NoSleep] Starting application...")
        print("[NoSleep] System sleep prevention is active")
        print("[NoSleep] Press Ctrl+C to exit")
        
        # Start the sleep prevention thread
        self.thread = threading.Thread(target=self.prevent_sleep, daemon=True)
        self.thread.start()
        
        # Set up and run the system tray icon in a separate thread
        self.setup_icon()
        icon_thread = threading.Thread(target=self.icon.run, daemon=True)
        icon_thread.start()
        
        # Keep main thread alive and responsive to Ctrl+C
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            pass

def main():
    app = NoSleepApp()
    try:
        app.run()
    except KeyboardInterrupt:
        pass
    finally:
        app.running = False
        if app.icon:
            app.icon.stop()
        if app.thread and app.thread.is_alive():
            app.thread.join(timeout=2)
        print("\n[NoSleep] Application stopped, sleep mode restored")
        sys.exit(0)

if __name__ == '__main__':
    main()
