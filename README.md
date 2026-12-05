# MacroPad Layers for Mac

Seven macro layers for the [Adafruit MacroPad RP2040](https://www.adafruit.com/product/5128), in the format of Adafruit's **MacroPad Hotkeys** app.

Turn the rotary encoder to switch layers. Each key lights up in its layer's theme color, and the display shows what every key does — no companion app, no configuration software. Everything is a plain text file you can read and edit.

That combination — multiple layers you switch with a dial, and a display that labels every key — is surprisingly rare in a macropad.

A full write-up of why each layer is laid out this way (in Japanese) is on the author's site, *make it*:
https://makeit.webclimbers.info/made-it/3macropad/

## Layers

| File | Layer | What it's for |
| --- | --- | --- |
| `10keys.py` | Numpad | Phone-style numeric keypad |
| `sheets.py` | Sheets | Spreadsheets: copy/paste, undo/redo, bold, date, `=SUM(`, save |
| `affinity.py` | Affinity | Affinity Photo / Designer shortcuts |
| `darktable.py` | darktable | Photo culling: star ratings, reject, pick, develop, export |
| `youtube.py` | YouTube | Playback: play/pause, seek, captions, mute, fullscreen |
| `browser.py` | Browser | Tabs and everyday browsing |
| `vscode.py` | VS Code | Writing: save, find, preview (Markdown), command palette |

Each file has 13 macros: 12 keys plus the encoder button.

Colors are kept dim on purpose (max around `0x40` per channel), with one theme color per layer, so you can tell which layer you're on the moment you turn the dial.

## Requirements

- Adafruit MacroPad RP2040
- CircuitPython with the MacroPad Hotkeys app from [Adafruit's MacroPad guide](https://learn.adafruit.com/macropad-hotkeys)

## Install

Copy the `.py` files into the `macros` folder on the **CIRCUITPY** drive. That's it — turn the encoder and the layers appear.

> **Note:** If you already have files with the same names (for example `youtube.py` from the sample set), they will be replaced. Rename your current files first if you want to keep them.

## Notes

- **macOS only.** These layers are built around the Command key. For Windows, most entries work if you replace `COMMAND` with `CONTROL`.
- **Labels are ASCII only**, because the MacroPad's display font has no Japanese glyphs.
- **darktable layer:** darktable has no dedicated "pick" shortcut, so the pick key sends Space (toggle selection) instead. The compare key (`\`) is the darkroom snapshot comparison.
- **VS Code layer:** the preview key sends Cmd+Shift+V (full preview). A two-step chord (Cmd+K then V, for preview to the side) was tried first, but VS Code does not reliably receive chord sequences sent as HID keystrokes.

## Make it yours

Each macro is a single line:

```python
(0x005000, 'save', [Keycode.COMMAND, 'S']),
#  color     label    key sequence
```

Fork this repo, change the colors, labels and keys to match your own apps, and drop the files back into `macros`. If seven layers are too many, delete files — Numpad, Sheets, Affinity and YouTube are the core four.

## License

MIT. Some files are modified versions of Adafruit's examples (originally by Emma Humphries and Phillip Burgess); their copyright notices are kept in the file headers, as the MIT license requires.

---

## 日本語

Adafruit MacroPad RP2040 用のマクロレイヤー7本です。ダイヤルを回してレイヤーを切り替え、キーはレイヤーごとの色で光り、液晶にキーの役割が表示されます。設定はテキストファイルの書き換えだけで、専用アプリは要りません。

使い方は、CIRCUITPY ドライブの `macros` フォルダに .py ファイルをコピーするだけです。同名のファイルがあると上書きされるので、今のファイルを残したい場合は先に別名にしてください。

Mac 専用（Cmd ベース）です。詳しい解説は make it の記事にあります。
https://makeit.webclimbers.info/made-it/3macropad/
