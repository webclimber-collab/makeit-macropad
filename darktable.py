# SPDX-FileCopyrightText: 2026 webclimbers
#
# SPDX-License-Identifier: MIT
#
# ファイル名: darktable.py
# このプログラムは: Adafruit の MACROPAD Hotkeys の形式で作った
#   darktable 選別 (ライトテーブル) 専用レイヤー
# Mac 専用。darktable のショートカットは Ctrl ベース (macOS でも Ctrl) なので注意
# 液晶は ASCII のみのため、ラベルは英字にしている。日本語の対応はコメント参照
# 要確認: darktable 側のキー割当てと手元で一致させること。
#   特に pick は darktable に専用キーがないため、選択トグル (Space) で代用している。
#   緑ラベル (F3) にしたければ 'pick' のキーを [Keycode.F3] に差し替える。
#   compare (\) は darkroom でのスナップショット比較。ライトテーブルでは効かないので
#   develop (d) で darkroom へ行ってから使う。

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

app = {                # REQUIRED dict, must be named 'app'
    'name' : 'Photo',  # Application name
    'macros' : [       # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- 星1 / 星3 / 星5
        (0x151500, 'star1', ['1']),
        (0x353500, 'star3', ['3']),
        (0x484800, 'star5', ['5']),
        # 2nd row ---------- 星なし / 却下 / ピック
        (0x0A0A0A, 'star0', ['0']),
        (0x400000, 'reject', ['r']),
        (0x005000, 'pick', [Keycode.SPACE]),
        # 3rd row ---------- 前へ / 次へ / 拡大 (プレビュー)
        (0x402200, 'prev', [Keycode.LEFT_ARROW]),
        (0x402200, 'next', [Keycode.RIGHT_ARROW]),
        (0x402200, 'zoom', ['z']),
        # 4th row ---------- 現像 (darkroom へ) / 比較 / 書出し
        (0x503000, 'develop', ['d']),
        (0x232323, 'compare', ['\\']),
        (0x005000, 'export', [Keycode.CONTROL, 'E']),
        # Encoder button ---
        (0x402200, '', [Keycode.CONTROL, 'E'])
    ]
}
