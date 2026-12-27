# SLOP-8

**Unofficial firmware for the Alesis MMT-8 MIDI sequencer**, based on the original version 1.11.

### ➜ [Make your firmware file in the browser: SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)

![The MMT-8 display showing SLOP-8 2.09](slop8_display.jpg)

> [!WARNING]
> This is fresh slop, we only had time to do a few tests, make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware.

## What it adds

- **Loop recording with overdub.** The original stops at the end of the part. SLOP-8 keeps going and adds to what you played.
- **Drop in and out** of recording as often as you like, without stopping.
- **Change the record track** while recording.
- **Mutes on the bar line**, and mutes stored in each part.
- **Quick parts:** choose a part with one key.
- **Remote control over MIDI:** change parts, tracks, PLAY, STOP, RECORD and more from another device.
- **A question before the memory is erased.**

Songs stay compatible with the original, over MIDI and by tape, in both directions.

All new functions on one card:

![Lid card with all new functions](lid_card.png)

## Files

| File | What it is |
|---|---|
| [Manual](SLOP-8_2.09_manual.md) ([PDF](SLOP-8_2.09_manual.pdf)) | How to use and install it |
| `SLOP-8_2.09.bps` | The firmware, as a patch for the original ROM |
| `index.html` | The patcher web page. Also works offline: download it and open it |
| `apply_patch.py` | Makes the firmware file from your ROM and the patch (needs Python 3, nothing else) |
| `SLOP-8_2.09_lid_card.pdf`, `..._2_on_A4.pdf` | Quick reference to put under the lid, 20.5 x 8.5 cm. Print the A4 sheet at 100% and cut along the lines |

## Bugs of the original that are fixed

These bugs are in the original firmware 1.11. SLOP-8 fixes them:

- **MIDI input could go dead** when too much data came in at once, until the MMT-8 sent something itself.
- **Impossible MIDI channel:** MIDI CHAN with one digit, then + or – within a second, could set a channel like 227.
- **Frozen display:** pressing RECORD with a part number half typed froze that display.
- **Late MIDI clock and click** at the loop point while recording.

## Make the firmware file in your browser

**[Open the SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)** and choose your original 1.11 ROM file. Your ROM is not uploaded: the patch is applied on your own computer.

## You need

- an Alesis MMT-8, and a copy of its original ROM, **version 1.11**. The ROM is Alesis's work and is not included here.
- an EPROM programmer and a 27C256 EPROM, or an EPROM emulator

Without the web page, with Python 3:

```
python3 apply_patch.py ORIGINAL.bin SLOP-8_2.09.bps SLOP-8_2.09.bin
```

| | Size | EPROM checksum | SHA-1 |
|---|---|---|---|
| Original 1.11 | 32,768 | 91C7 | `149bc5ea46466537de4074820c66a2296ea43bc1` |
| SLOP-8 2.09 | 32,768 | 6399 | `e0986866bed4c9195a3a64312c400248593a2b98` |

The [manual](SLOP-8_2.09_manual.md#installing) has the full steps.

## Before you try it

**Save your songs first and keep the original chip.** This was developed with an AI (Claude) and tested on one real MMT-8 and in an emulator. The manual lists what was tested where, and the known limits. Use it at your own risk.

Not made, supported or approved by Alesis. Alesis and MMT-8 are names of their owner.

## Licence

MIT, see [LICENSE](LICENSE). It covers the manual, the script and the changes made for SLOP-8, not the original Alesis firmware.
