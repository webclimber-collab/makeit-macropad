# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: sheets.py
# このプログラムは: Adafruit の MACROPAD Hotkeys の形式で作った
#   スプレッドシート用レイヤー (Google スプレッドシート / Excel 向け)
# Mac 専用 (Cmd ベース。Windows では Cmd を Ctrl に置き換えた別版が要る)
# 液晶は ASCII のみのため、ラベルは英字にしている。日本語の対応はコメント参照
# 注意: Sheets と Excel で微妙に違うキーは手元で合わせること

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Sheets', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- コピー / 貼付け / カット
        (0x005020, 'copy', [Keycode.COMMAND, 'C']),
        (0x005020, 'paste', [Keycode.COMMAND, 'V']),
        (0x005020, 'cut', [Keycode.COMMAND, 'X']),
        # 2nd row ---------- 戻す / やり直し / 値貼付け
        (0x003060, 'undo', [Keycode.COMMAND, 'Z']),
        (0x003060, 'redo', [Keycode.COMMAND, Keycode.SHIFT, 'Z']),
        (0x005020, 'pasteV', [Keycode.COMMAND, Keycode.SHIFT, 'V']),
        # 3rd row ---------- 太字 / 日付 / =SUM(
        (0x404000, 'bold', [Keycode.COMMAND, 'B']),
        (0x404000, 'date', [Keycode.COMMAND, ';']),
        (0x404000, '=SUM(', ['=SUM(']),
        # 4th row ---------- 保存 / 印刷 / 書式コピー
        (0x005000, 'save', [Keycode.COMMAND, 'S']),
        (0x232323, 'print', [Keycode.COMMAND, 'P']),
        (0x404000, 'fmt', [Keycode.COMMAND, Keycode.OPTION, 'C']),
        # Encoder button --- Enter (入力の確定が一番多いので)
        (0x005000, '', [Keycode.RETURN])
    ]
}
