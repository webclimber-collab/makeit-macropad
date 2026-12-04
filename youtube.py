# SPDX-FileCopyrightText: 2021 Phillip Burgess for Adafruit Industries
# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: youtube.py
# About: YouTube layer modified from Adafruit's MACROPAD Hotkeys sample
#   (2026-12-03: 4th-row tab keys replaced with captions (C) and mute (M);
#    tab switching moved to the browser layer)
# Mac only. Labels are in English because the LCD displays ASCII only
# Note: leftover sample comments for other apps
#   (Path-drawing tool / Save for web, etc.) have been removed

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                         # REQUIRED dict, must be named 'app'
    'name' : 'Chrome YouTube', # Application name
    'macros' : [                # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ----------
        (0x400000, 'slow', ['<']),
        (0x400000, 'pause', ['K']),
        (0x400000, 'fast', ['>']),
        # 2nd row ----------
        (0x003050, 'vol-', [Keycode.DOWN_ARROW]),
        (0x232323, 'full', ['F']),
        (0x003050, 'vol+', [Keycode.UP_ARROW]),
        # 3rd row ----------
        (0x301800, 'mini', ['i']),
        (0x232323, 'search', ['/']),
        (0x301800, 'next', ['N']),
        # 4th row ----------
        (0x232323, 'CC', ['C']),
        (0x000000, 'chrome', []),
        (0x400040, 'mute', ['M']),
        # Encoder button ---
        (0x101010, '', [Keycode.COMMAND, Keycode.OPTION, 'S'])
    ]
}
