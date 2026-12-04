# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# File: vscode.py
# About: VS Code layer in Adafruit MACROPAD Hotkeys format
#   (for writing Hugo articles)
# Mac only (Cmd-based; Windows needs a Ctrl version)
# Labels are in English because the LCD displays ASCII only
# Preview is Cmd+Shift+V (full-screen preview).
#   It was originally the side preview (Cmd+K then V), but VS Code did not accept
#   the two-step chord sent over HID, so it was changed to the one-shot full-screen
#   preview (verified on hardware 2026-12-03; full-screen on a second display works better)

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'VS Code', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- save / find / replace
        (0x005000, 'save', [Keycode.COMMAND, 'S']),
        (0x004060, 'find', [Keycode.COMMAND, 'F']),
        (0x004060, 'replace', [Keycode.COMMAND, Keycode.OPTION, 'F']),
        # 2nd row ---------- comment / format / terminal
        (0x280048, 'cmt', [Keycode.COMMAND, '/']),
        (0x280048, 'fmt', [Keycode.SHIFT, Keycode.OPTION, 'F']),
        (0x280048, 'term', [Keycode.CONTROL, Keycode.GRAVE_ACCENT]),
        # 3rd row ---------- go to definition / go back / copy line down
        (0x004060, 'def', [Keycode.F12]),
        (0x004060, 'back', [Keycode.CONTROL, '-']),
        (0x280048, 'dup', [Keycode.SHIFT, Keycode.OPTION, Keycode.DOWN_ARROW]),
        # 4th row ---------- delete line / preview / word wrap
        (0x400000, 'delLn', [Keycode.COMMAND, Keycode.SHIFT, 'K']),
        (0x232323, 'prev', [Keycode.COMMAND, Keycode.SHIFT, 'V']),
        (0x101010, 'wrap', [Keycode.OPTION, 'Z']),
        # Encoder button --- command palette
        (0x232323, '', [Keycode.COMMAND, Keycode.SHIFT, 'P'])
    ]
}
