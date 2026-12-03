# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: vscode.py
# このプログラムは: Adafruit の MACROPAD Hotkeys の形式で作った VS Code レイヤー
#   (Hugo の記事書き用)
# Mac 専用 (Cmd ベース。Windows では Cmd を Ctrl に置き換えた別版が要る)
# 液晶は ASCII のみのため、ラベルは英字にしている。日本語の対応はコメント参照
# 横プレビュー (Cmd+K のあと V) は、Adafruit 公式の書き方にならって
#   [Keycode.COMMAND, 'K', -Keycode.COMMAND, 'V'] としている
#   (Cmd を押したまま K、Cmd を離してから V)。全面プレビューにしたいときは
#   [Keycode.COMMAND, Keycode.SHIFT, 'V'] に差し替える

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'VS Code', # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- 保存 / 検索 / 置換
        (0x005000, 'save', [Keycode.COMMAND, 'S']),
        (0x004060, 'find', [Keycode.COMMAND, 'F']),
        (0x004060, 'replace', [Keycode.COMMAND, Keycode.OPTION, 'F']),
        # 2nd row ---------- コメント / 整形 / ターミナル
        (0x280048, 'cmt', [Keycode.COMMAND, '/']),
        (0x280048, 'fmt', [Keycode.SHIFT, Keycode.OPTION, 'F']),
        (0x280048, 'term', [Keycode.CONTROL, Keycode.GRAVE_ACCENT]),
        # 3rd row ---------- 定義へ / 戻る / 行複製
        (0x004060, 'def', [Keycode.F12]),
        (0x004060, 'back', [Keycode.CONTROL, '-']),
        (0x280048, 'dup', [Keycode.SHIFT, Keycode.OPTION, Keycode.DOWN_ARROW]),
        # 4th row ---------- 行削除 / 横プレビュー / 折返し
        (0x400000, 'delLn', [Keycode.COMMAND, Keycode.SHIFT, 'K']),
        (0x232323, 'prev', [Keycode.COMMAND, 'K', -Keycode.COMMAND, 'V']),
        (0x101010, 'wrap', [Keycode.OPTION, 'Z']),
        # Encoder button --- コマンドパレット
        (0x232323, '', [Keycode.COMMAND, Keycode.SHIFT, 'P'])
    ]
}
