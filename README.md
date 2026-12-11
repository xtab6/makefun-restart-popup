# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/xtab6/makefun-restart-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/xtab6/makefun-restart-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A program that writes one brutally honest "Restart Required to Install
Updates" notification line — the popup that appears at the exact moment
you have 40 unsaved tabs open.

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
"Restart Required to Update: The Honest One-Line Popup".

## The line

> Restart required to install updates. Your 40 unsaved tabs are already gone — this popup is only asking permission to say it out loud.

## How it works

`main.py` writes that single line (133 characters, plain text, no
trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. No network, no
input, no randomness — the same line on every run, because the truth
does not change.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
