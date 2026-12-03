# SPDX-FileCopyrightText: 2021 Phillip Burgess for Adafruit Industries
# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: affinity.py
# このプログラムは: Adafruit の MACROPAD Hotkeys サンプルを Affinity 用に変更したもの
#   (2026-12-03: 空いていた 4 行目中央に redo を追加)
# Mac 専用 (Cmd ベース)。Affinity 側で回転 (Ctrl+L / Ctrl+R) の割当てが必要
# 液晶は ASCII のみのため、ラベルは英字にしている

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                         # REQUIRED dict, must be named 'app'
    'name' : 'Affinity',       # Application name
    'macros' : [                # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ----------
        (0x301840, 'pen', ['p']),
        (0x301840, 'move', ['v']),
        (0x301840, 'node', ['a']),
        # 2nd row ----------
        (0x380038, 'left', [Keycode.CONTROL, 'l']),
        (0x380038, 'level', [Keycode.CONTROL, Keycode.COMMAND, 'R']),
        (0x380038, 'right', [Keycode.CONTROL, 'r']),
        # 3rd row ----------
        (0x404000, 'zoom-', [Keycode.COMMAND, '-']),
        (0x404000, '100%', [Keycode.COMMAND, '1']),
        (0x404000, 'zoom+', [Keycode.COMMAND, '+']),
        # 4th row ----------
        (0x400000, 'undo', [Keycode.COMMAND, 'z']),
        (0x005000, 'redo', [Keycode.COMMAND, Keycode.SHIFT, 'Z']),
        (0x301840, 'pencil', ['n']),
        # Encoder button ---
        (0x232323, '', [Keycode.COMMAND, Keycode.OPTION, 'S'])
    ]
}
