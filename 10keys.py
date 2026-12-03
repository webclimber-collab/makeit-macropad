# SPDX-FileCopyrightText: 2021 Emma Humphries for Adafruit Industries
# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: 10keys.py
# このプログラムは: Adafruit の MACROPAD Hotkeys サンプル (numpad) を
#   テンキー用に変更したもの (電話タイプ配置、Enter 追加、色をそろえた版)
# Mac 専用 (Cmd は使わないが、他のレイヤーとそろえて Mac 前提)
# 液晶は ASCII のみのため、ラベルは英字にしている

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
