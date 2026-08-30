from data_loader import load_json, save_json
from settings import SETTINGS_PATH, AVAILABLE_RESOLUTIONS

DEFAULT_SETTINGS = {
    "resolution": list(AVAILABLE_RESOLUTIONS[0]),
    "fullscreen": False,
    "master_volume": 1.0,
    "music_volume": 1.0,
    "effect_volume": 1.0
}

class GameSettings:
    def __init__(self):
        try:
            data = load_json(SETTINGS_PATH)
        except FileNotFoundError:
            data = DEFAULT_SETTINGS.copy()

        self.resolution = tuple(data.get("resolution", DEFAULT_SETTINGS["resolution"]))
        self.fullscreen = data.get("fullscreen", False)
        self.master_volume = data.get("master_volume", 1.0)
        self.music_volume = data.get("music_volume", 1.0)
        self.effects_volume = data.get("effects_volume", 1.0)

        if self.resolution not in AVAILABLE_RESOLUTIONS:
            self.resolution = AVAILABLE_RESOLUTIONS[0]