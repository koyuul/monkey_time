import lvgl as lv

from lib.components.screens.base_screen import BaseScreen
from lib.components.widgets.alarm_widget import AlarmWidget
from lib.components.widgets.clock_widget import ClockWidget
from lib.components.widgets.focus_widget import FocusWidget


class ClockScreen(BaseScreen):
    def __init__(self, time_manager):
        super().__init__()
        self.time_manager = time_manager
        
    def build(self):
        super().build()
        clock_widget = ClockWidget(self.root, 4, 2, self.time_manager)
        self.place_widget(clock_widget, 2, 1)
        self.add_widget(clock_widget)

        alarm_widget = AlarmWidget(self.root, 3, 1, self.time_manager)
        self.place_widget(alarm_widget, 3, 0)
        self.add_widget(alarm_widget)

        focus_widget = FocusWidget(self.root, 2, 4, self.time_manager)
        self.place_widget(focus_widget, 0, 0)
        self.add_widget(focus_widget)

    def enter(self):
        super().enter()

    def leave(self):
        super().leave()