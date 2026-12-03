# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: browser.py
# このプログラムは: Adafruit の MACROPAD Hotkeys の形式で作ったブラウザ汎用レイヤー
# Mac 専用 (Cmd ベース。Windows では Cmd を Ctrl に置き換えた別版が要る)
# 液晶は ASCII のみのため、ラベルは英字にしている。日本語の対応はコメント参照
# スクショは Cmd+Shift+4 (範囲選択)。フル画面なら Cmd+Shift+3 に差し替える

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Browser', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- 戻る / 進む / 再読込
        (0x004060, 'back', [Keycode.COMMAND, '[']),
        (0x004060, 'fwd', [Keycode.COMMAND, ']']),
        (0x404000, 'reload', [Keycode.COMMAND, 'R']),
        # 2nd row ---------- 新規タブ / 閉じる / タブ復活
        (0x005000, 'newTab', [Keycode.COMMAND, 'T']),
        (0x400000, 'close', [Keycode.COMMAND, 'W']),
        (0x005000, 'reopen', [Keycode.COMMAND, Keycode.SHIFT, 'T']),
        # 3rd row ---------- 検索 / アドレス / ブックマーク
        (0x404000, 'find', [Keycode.COMMAND, 'F']),
        (0x404000, 'addr', [Keycode.COMMAND, 'L']),
        (0x404000, 'bkmk', [Keycode.COMMAND, 'D']),
        # 4th row ---------- 前タブ / 次タブ / スクショ
        (0x004060, 'prevTab', [Keycode.COMMAND, Keycode.SHIFT, '[']),
        (0x004060, 'nextTab', [Keycode.COMMAND, Keycode.SHIFT, ']']),
        (0x232323, 'shot', [Keycode.COMMAND, Keycode.SHIFT, '4']),
        # Encoder button --- シークレットウィンドウ
        (0x300030, '', [Keycode.COMMAND, Keycode.SHIFT, 'N'])
    ]
}
