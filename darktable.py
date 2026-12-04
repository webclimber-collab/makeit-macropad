# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: darktable.py
# About: darktable culling layer (lighttable) in Adafruit MACROPAD Hotkeys format
# Mac only. Note: darktable shortcuts are Ctrl-based even on macOS
# Labels are in English because the LCD displays ASCII only
# Check against your darktable key assignments:
#   'pick' has no dedicated key in darktable, so it uses the selection toggle (Space).
#   Change 'pick' to [Keycode.F3] if you prefer the green color label.
#   compare (\) is snapshot comparison in the darkroom; it does not work in the lighttable,
#   so go to the darkroom with develop (d) first.

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Photo',  # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- star 1 / star 3 / star 5
        (0x151500, 'star1', ['1']),
        (0x353500, 'star3', ['3']),
        (0x484800, 'star5', ['5']),
        # 2nd row ---------- no star / reject / pick
        (0x0A0A0A, 'star0', ['0']),
        (0x400000, 'reject', ['r']),
        (0x005000, 'pick', [Keycode.SPACE]),
        # 3rd row ---------- previous / next / zoom (preview)
        (0x402200, 'prev', [Keycode.LEFT_ARROW]),
        (0x402200, 'next', [Keycode.RIGHT_ARROW]),
        (0x402200, 'zoom', ['z']),
        # 4th row ---------- develop (to darkroom) / compare / export
        (0x503000, 'develop', ['d']),
        (0x232323, 'compare', ['\\']),
        (0x005000, 'export', [Keycode.CONTROL, 'E']),
        # Encoder button ---
        (0x402200, '', [Keycode.CONTROL, 'E'])
    ]
}
