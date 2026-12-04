# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: browser.py
# About: General browser layer in Adafruit MACROPAD Hotkeys format
# Mac only (Cmd-based; Windows needs a Ctrl version)
# Labels are in English because the LCD displays ASCII only
# Screenshot is Cmd+Shift+4 (area). Use Cmd+Shift+3 for full screen

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Browser', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- back / forward / reload
        (0x004060, 'back', [Keycode.COMMAND, '[']),
        (0x004060, 'fwd', [Keycode.COMMAND, ']']),
        (0x404000, 'reload', [Keycode.COMMAND, 'R']),
        # 2nd row ---------- new tab / close / reopen closed tab
        (0x005000, 'newTab', [Keycode.COMMAND, 'T']),
        (0x400000, 'close', [Keycode.COMMAND, 'W']),
        (0x005000, 'reopen', [Keycode.COMMAND, Keycode.SHIFT, 'T']),
        # 3rd row ---------- find / address bar / bookmark
        (0x404000, 'find', [Keycode.COMMAND, 'F']),
        (0x404000, 'addr', [Keycode.COMMAND, 'L']),
        (0x404000, 'bkmk', [Keycode.COMMAND, 'D']),
        # 4th row ---------- previous tab / next tab / screenshot
        (0x004060, 'prevTab', [Keycode.COMMAND, Keycode.SHIFT, '[']),
        (0x004060, 'nextTab', [Keycode.COMMAND, Keycode.SHIFT, ']']),
        (0x232323, 'shot', [Keycode.COMMAND, Keycode.SHIFT, '4']),
        # Encoder button --- private window
        (0x300030, '', [Keycode.COMMAND, Keycode.SHIFT, 'N'])
    ]
}
