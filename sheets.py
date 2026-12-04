# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: sheets.py
# About: Spreadsheet layer in Adafruit MACROPAD Hotkeys format
#   (for Google Sheets / Excel)
# Mac only (Cmd-based; Windows needs a Ctrl version)
# Labels are in English because the LCD displays ASCII only
# Note: a few keys differ slightly between Sheets and Excel; adjust to your app

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Sheets', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- copy / paste / cut
        (0x005020, 'copy', [Keycode.COMMAND, 'C']),
        (0x005020, 'paste', [Keycode.COMMAND, 'V']),
        (0x005020, 'cut', [Keycode.COMMAND, 'X']),
        # 2nd row ---------- undo / redo / paste values
        (0x003060, 'undo', [Keycode.COMMAND, 'Z']),
        (0x003060, 'redo', [Keycode.COMMAND, Keycode.SHIFT, 'Z']),
        (0x005020, 'pasteV', [Keycode.COMMAND, Keycode.SHIFT, 'V']),
        # 3rd row ---------- bold / today's date / =SUM(
        (0x404000, 'bold', [Keycode.COMMAND, 'B']),
        (0x404000, 'date', [Keycode.COMMAND, ';']),
        (0x404000, '=SUM(', ['=SUM(']),
        # 4th row ---------- save / print / copy formatting
        (0x005000, 'save', [Keycode.COMMAND, 'S']),
        (0x232323, 'print', [Keycode.COMMAND, 'P']),
        (0x404000, 'fmt', [Keycode.COMMAND, Keycode.OPTION, 'C']),
        # Encoder button --- Enter (the most-used key)
        (0x005000, '', [Keycode.RETURN])
    ]
}
