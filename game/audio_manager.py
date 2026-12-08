
import pygame
from pathlib import Path


class AudioManager:

    def __init__(self):

        base_path = Path(__file__).resolve().parent.parent
        self.sounds_path = base_path / "assests" / "sounds"
        self.effects_path = self.sounds_path / "effects_vgm"

        self.music_volume = 0.35
        self.effects_volume = 0.65
        self.muted = False

        self.current_music = None
        self.effects = {}

        self.load_effects()

    def load_effects(self):

        files = {
            "money": self.sounds_path / "sound_money.wav",
            "rare": self.sounds_path / "sound_money_rare.wav",
            "game_over": self.effects_path / "gameOver.wav",
            "victory": self.effects_path / "victory.wav"
        }

        for name, path in files.items():

            try:
                if path.exists():
                    sound = pygame.mixer.Sound(str(path))
                    self.effects[name] = sound
                    sound.set_volume(self.effects_volume)
                else:
                    print(f"Arquivo não encontrado: {path}")

            except pygame.error as error:
                print(f"Erro ao carregar {name}: {error}")

    def play_music(self, music_name):

        if self.current_music == music_name:
            return

        files = {
            "menu": self.effects_path / "menu.mp3",
            "gameplay": self.effects_path / "gameBackground.mp3"
        }

        path = files.get(music_name)

        if path is None or not path.exists():
            print(f"Música não encontrada: {music_name}")
            return

        try:
            pygame.mixer.music.load(str(path))
            pygame.mixer.music.play(-1)

            self.current_music = music_name
            self.update_music_volume()

        except pygame.error as error:
            print(f"Erro ao reproduzir música: {error}")

    def stop_music(self):

        pygame.mixer.music.stop()
        self.current_music = None

    def pause_music(self):

        pygame.mixer.music.pause()

    def resume_music(self):

        pygame.mixer.music.unpause()

    def play_effect(self, effect_name):

        sound = self.effects.get(effect_name)

        if sound and not self.muted:
            sound.play()

    def set_music_volume(self, volume):

        self.music_volume = max(0.0, min(1.0, volume))
        self.update_music_volume()

    def set_effects_volume(self, volume):

        self.effects_volume = max(0.0, min(1.0, volume))

        for sound in self.effects.values():
            sound.set_volume(
                0 if self.muted else self.effects_volume
            )

    def update_music_volume(self):

        volume = 0 if self.muted else self.music_volume
        pygame.mixer.music.set_volume(volume)

    def toggle_mute(self):

        self.muted = not self.muted

        self.update_music_volume()
        self.set_effects_volume(self.effects_volume)

    def set_muted(self, muted):

        self.muted = muted

        self.update_music_volume()
        self.set_effects_volume(self.effects_volume)
