import math

import lvgl as lv

from lib.components.widgets.base_widget import BaseWidget


class FocusWidget(BaseWidget):
    def __init__(self, parent, width, height, time_manager, completed_cycles=0):
        super().__init__(parent, width, height)
        self.time_manager = time_manager

        self.root.set_flex_flow(lv.FLEX_FLOW.COLUMN)
        self.root.set_flex_align(
            lv.FLEX_ALIGN.CENTER,
            lv.FLEX_ALIGN.CENTER,
            lv.FLEX_ALIGN.CENTER,
        )
        self.root.set_style_pad_all(0, 0)

        # Temporary border to visualize widget bounds
        # self.root.set_style_border_width(1, 0)
        # self.root.set_style_border_color(self.palette["NEUTRAL_MUTED"], 0)


        # Half circle along the left edge arcing from grid (0, 0.5) to (0, 3.5)
        cell_px = 80
        start_y = int(0.5 * cell_px)
        end_y = int(3.5 * cell_px)
        diameter = end_y - start_y
        radius = diameter // 2

        self.arc = lv.arc(self.root)
        self.arc.add_flag(lv.obj.FLAG.FLOATING)
        self.arc.remove_flag(lv.obj.FLAG.CLICKABLE)
        self.arc.set_size(diameter, diameter)
        self.arc.set_pos(-radius, start_y)
        self.arc.set_bg_angles(0, 90)
        self.arc.set_angles(270, 270)
        self.arc.set_style_arc_width(radius, lv.PART.MAIN)
        self.arc.set_style_arc_rounded(False, lv.PART.MAIN)
        self.arc.set_style_arc_color(self.palette["ACCENT"], lv.PART.MAIN)
        self.arc.set_style_arc_opa(0, lv.PART.INDICATOR)
        self.arc.set_style_bg_opa(0, lv.PART.KNOB)
        self.arc.set_style_pad_all(0, lv.PART.KNOB)

        # Daily focus cycle indicator dots (default target: 8 cycles)
        self.target_cycles = 8
        self.completed_cycles = 0
        self.cycle_dots = []
        self._create_cycle_dots(radius, start_y)
        self.set_completed_cycles(completed_cycles)

    def _create_cycle_dots(self, radius, start_y):
        dot_size = 8
        orbit_radius = radius + 12
        center_y = start_y + radius
        step_deg = 180.0 / self.target_cycles

        for i in range(self.target_cycles):
            angle_rad = math.radians(-90.0 + (i + 0.5) * step_deg)
            x = int(round(orbit_radius * math.cos(angle_rad))) - (dot_size // 2)
            y = int(round(center_y + orbit_radius * math.sin(angle_rad))) - (dot_size // 2)

            dot = lv.obj(self.root)
            dot.add_flag(lv.obj.FLAG.FLOATING)
            dot.remove_flag(lv.obj.FLAG.CLICKABLE)
            dot.remove_flag(lv.obj.FLAG.SCROLLABLE)
            dot.set_size(dot_size, dot_size)
            dot.set_pos(x, y)
            dot.set_style_radius(lv.RADIUS_CIRCLE, 0)
            dot.set_style_pad_all(0, 0)
            self.cycle_dots.append(dot)

    def complete_cycle(self):
        """Increment completed cycles by one and update the cycle dots."""
        self.set_completed_cycles(self.completed_cycles + 1)

    def reset_cycles(self):
        """Reset completed cycles to zero and clear all cycle dots."""
        self.set_completed_cycles(0)

    def set_completed_cycles(self, count):
        self.completed_cycles = max(0, min(self.target_cycles, count))
        for i, dot in enumerate(self.cycle_dots):
            if i < self.completed_cycles:
                dot.set_style_bg_opa(255, 0)
                dot.set_style_bg_color(self.palette["ACCENT"], 0)
                dot.set_style_border_width(0, 0)
            else:
                dot.set_style_bg_opa(0, 0)
                dot.set_style_border_width(1, 0)
                dot.set_style_border_color(self.palette["NEUTRAL_MUTED"], 0)
