from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
import math

class AudioHandler:
    def __init__(self):
        self.volume = self._get_volume_interface()

    def _get_volume_interface(self):
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        return interface.QueryInterface(IAudioEndpointVolume)

    def get_volume(self):
        """Returns volume level as an integer between 0 and 100."""
        return int(self.volume.GetMasterVolumeLevelScalar() * 100)

    def set_volume(self, level):
        """Sets volume level. Level should be 0-100."""
        scalar = max(0.0, min(1.0, level / 100.0))
        self.volume.SetMasterVolumeLevelScalar(scalar, None)

    def is_muted(self):
        return self.volume.GetMute() == 1

    def toggle_mute(self):
        new_state = not self.is_muted()
        self.volume.SetMute(1 if new_state else 0, None)
        return new_state

    def volume_up(self, step=5):
        current = self.get_volume()
        self.set_volume(current + step)

    def volume_down(self, step=5):
        current = self.get_volume()
        self.set_volume(current - step)
