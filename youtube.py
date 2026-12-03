# SPDX-FileCopyrightText: 2021 Phillip Burgess for Adafruit Industries
# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: youtube.py
# このプログラムは: Adafruit の MACROPAD Hotkeys サンプルを YouTube 用に変更したもの
#   (2026-12-03: 4 行目のタブ移動を字幕 (C) とミュート (M) に差し替え。
#    タブ移動はブラウザレイヤーへ移した)
# Mac 専用。液晶は ASCII のみのため、ラベルは英字にしている
# 注意: 元のコード内コメントに混ざっていた別アプリ用サンプル
#   (Path-drawing tool / Save for web など) は除去済み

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
