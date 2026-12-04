# SPDX-FileCopyrightText: 2021 Emma Humphries for Adafruit Industries
# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: 10keys.py
# About: Numpad layer modified from Adafruit's MACROPAD Hotkeys sample
#   (phone-style layout, Enter added, colors unified)
# Mac only (uses no Cmd keys, but Mac-oriented like the other layers)
# Labels are in English because the LCD displays ASCII only

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Numpad', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ----------
        (0x232323, '1', ['1']),
        (0x232323, '2', ['2']),
        (0x232323, '3', ['3']),
        # 2nd row ----------
        (0x232323, '4', ['4']),
        (0x232323, '5', ['5']),
        (0x232323, '6', ['6']),
        # 3rd row ----------
        (0x232323, '7', ['7']),
        (0x232323, '8', ['8']),
        (0x232323, '9', ['9']),
        # 4th row ----------
        (0x101010, '.', ['.']),
        (0x232323, '0', ['0']),
        (0x005000, 'Enter', [Keycode.RETURN]),
        # Encoder button ---
        (0x400000, '', [Keycode.BACKSPACE])
    ]
}
