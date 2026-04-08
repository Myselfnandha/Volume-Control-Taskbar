import pystray
from PIL import Image
import os
import sys
import threading
import time
from audio_handler import AudioHandler

class VolumeApp:
    def __init__(self):
        self.audio = AudioHandler()
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.assets_path = os.path.join(self.base_path, "assets")
        
        self.icon_active = self._load_icon("icon_active.png")
        self.icon_muted = self._load_icon("icon_muted.png")
        
        self.icon = pystray.Icon(
            "VolumeControl",
            icon=self.icon_active,
            title="Volume Control",
            menu=pystray.Menu(
                pystray.MenuItem("Volume Up", self.on_volume_up),
                pystray.MenuItem("Volume Down", self.on_volume_down),
                pystray.MenuItem("Toggle Mute", self.on_toggle_mute, default=True),
                pystray.Menu.Separator(),
                pystray.MenuItem("Exit", self.on_exit)
            )
        )
        
    def _load_icon(self, filename):
        path = os.path.join(self.assets_path, filename)
        if not os.path.exists(path):
            # Fallback to a simple colored square if icon missing
            return Image.new('RGB', (64, 64), color=(255, 255, 255))
        return Image.open(path)

    def update_icon(self):
        if self.audio.is_muted():
            self.icon.icon = self.icon_muted
        else:
            self.icon.icon = self.icon_active
        
        # Update tooltip with current volume
        vol = self.audio.get_volume()
        prefix = "MUTED" if self.audio.is_muted() else f"{vol}%"
        self.icon.title = f"Volume: {prefix}"

    def on_toggle_mute(self, icon, item):
        self.audio.toggle_mute()
        self.update_icon()

    def on_volume_up(self, icon, item):
        self.audio.volume_up()
        self.update_icon()

    def on_volume_down(self, icon, item):
        self.audio.volume_down()
        self.update_icon()

    def on_exit(self, icon, item):
        self.icon.stop()

    def run(self):
        # Start a background thread to occasionally sync icon state 
        # (in case volume changed via external hotkeys)
        def sync_thread():
            while self.icon.visible:
                self.update_icon()
                time.sleep(2)
        
        threading.Thread(target=sync_thread, daemon=True).start()
        self.icon.run()

if __name__ == "__main__":
    app = VolumeApp()
    app.run()
