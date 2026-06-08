from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.core.window import Window
import os

# Инициализация музыки (будет работать только на Android)
try:
    import pygame
    pygame.mixer.init()
    MUSIC_AVAILABLE = True
except:
    MUSIC_AVAILABLE = False

class MusicCardApp(App):
    def build(self):
        # Настройка окна
        Window.clearcolor = (0.9, 0.2, 0.3, 1)  # Красный фон
        
        # Поиск музыкального файла
        self.music_file = None
        possible_paths = [
            'song.mp3'
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                self.music_file = path
                break
        
        # Создание интерфейса
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        # Заголовок
        title = Label(
            text="[b][size=40]🎉 Делал для тебя 🎉[/size][/b]",
            markup=True,
            size_hint=(1, 0.25),
            color=(1, 1, 1, 1)
        )
        layout.add_widget(title)
        
        # Текст поздравления (будет печататься)
        self.greeting = Label(
            text="",
            markup=True,
            size_hint=(1, 0.5),
            color=(1, 1, 0.8, 1),
            font_size='18sp',
            halign='center',
            valign='middle'
        )
        self.greeting.bind(size=self.greeting.setter('text_size'))
        layout.add_widget(self.greeting)
        
        # Кнопка музыки
        if self.music_file and MUSIC_AVAILABLE:
            self.music_btn = Button(
                text="🎵 ВКЛЮЧИТЬ МУЗЫКУ 🎵",
                size_hint=(1, 0.15),
                background_color=(0.2, 0.6, 0.2, 1)
            )
            self.music_btn.bind(on_press=self.toggle_music)
            self.music_playing = False
        else:
            self.music_btn = Button(
                text="❌ МУЗЫКА НЕ НАЙДЕНА ❌",
                size_hint=(1, 0.15),
                disabled=True
            )
        layout.add_widget(self.music_btn)
        
        # Кнопка выхода
        exit_btn = Button(
            text="ЗАКРЫТЬ",
            size_hint=(1, 0.1),
            background_color=(0.3, 0.3, 0.3, 1)
        )
        exit_btn.bind(on_press=lambda x: self.stop())
        layout.add_widget(exit_btn)
        
        # Запуск анимации текста
        self.full_text = (
            "[b]Ты самая лучшая подруга[/b]\n\n"
            "Ты одна такая красивая для меня\n\n"
            "✨ Ты та с которой я просто не смогу не общаться каждый день ✨\n"
            "🎈 Пусть все мечты сбываются! 🎈\n\n"
            "❤️ С любовью, твой друг Дима❤️"
        )
        self.text_index = 0
        self.type_text()
        
        return layout
    
    def type_text(self, dt=None):
        """Эффект печатающегося текста"""
        if self.text_index < len(self.full_text):
            self.greeting.text = self.full_text[:self.text_index + 1]
            self.text_index += 1
            Clock.schedule_once(self.type_text, 0.04)
    
    def toggle_music(self, instance):
        """Включение/выключение музыки"""
        if not self.music_file or not MUSIC_AVAILABLE:
            return
        
        if not self.music_playing:
            try:
                pygame.mixer.music.load(self.music_file)
                pygame.mixer.music.play(-1)  # -1 = бесконечно
                self.music_playing = True
                self.music_btn.text = "🔇 ВЫКЛЮЧИТЬ МУЗЫКУ 🔇"
                self.music_btn.background_color = (0.8, 0.2, 0.2, 1)
            except:
                self.music_btn.text = "⚠️ ОШИБКА"
        else:
            pygame.mixer.music.stop()
            self.music_playing = False
            self.music_btn.text = "🎵 ВКЛЮЧИТЬ МУЗЫКУ 🎵"
            self.music_btn.background_color = (0.2, 0.6, 0.2, 1)

if __name__ == '__main__':
    MusicCardApp().run()
