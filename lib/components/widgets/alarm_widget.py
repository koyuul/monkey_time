import lvgl as lv

from lib.components.widgets.base_widget import BaseWidget


class AlarmWidget(BaseWidget):
    def load_png_dsc(self, path):
        with open(path, "rb") as f:
            data = f.read()
        return lv.image_dsc_t({
            "data_size": len(data),
            "data": data,
        })
    
    def _create_alarm_entry(self, image_dsc, time_text):
        container = lv.obj(self.root)
        container.set_size(lv.SIZE_CONTENT, lv.SIZE_CONTENT)
        container.set_style_bg_opa(0, 0)
        container.set_style_border_width(0, 0)
        container.set_style_pad_all(0, 0)
        container.set_style_pad_row(2, 0)
        container.remove_flag(lv.obj.FLAG.SCROLLABLE)
        container.set_flex_flow(lv.FLEX_FLOW.COLUMN)
        container.set_flex_align(
            lv.FLEX_ALIGN.CENTER,
            lv.FLEX_ALIGN.CENTER,
            lv.FLEX_ALIGN.CENTER,
        )

        image = lv.image(container)
        image.set_src(image_dsc)

        label = lv.label(container)
        label.set_style_text_font(self.fonts["space_sans_serif_sm"], 0)
        label.set_style_text_color(self.palette["NEUTRAL_MUTED"], 0)
        label.set_text(time_text)

        return container, image, label

    def __init__(self, parent, width, height, time_manager):
        super().__init__(parent, width, height)
        self.time_manager = time_manager

        self.root.set_flex_flow(lv.FLEX_FLOW.ROW)
        self.root.set_flex_align(
            lv.FLEX_ALIGN.SPACE_EVENLY,  # Horizontal: spread entries evenly across width
            lv.FLEX_ALIGN.CENTER,        # Vertical: centered within widget height
            lv.FLEX_ALIGN.CENTER,
        )
        self.root.set_style_pad_all(0, 0)

        # Keep image descriptor referenced on self so MicroPython GC does not free it
        self.sleepy_dsc = self.load_png_dsc("./sleepy.png")
        self.content, self.image, self.sleep_time = self._create_alarm_entry(self.sleepy_dsc, "11:30")
        
        self.arrow = lv.label(self.root)
        self.arrow.set_style_text_color(self.palette["NEUTRAL_MUTED"], 0)
        self.arrow.set_text(">")

        self.wakey_dsc = self.load_png_dsc("./wakey.png") 
        self.wake_content, self.wake_image, self.wake_time = self._create_alarm_entry(self.wakey_dsc, "7:30")
        # self.root.set_style_border_width(0, 0)

