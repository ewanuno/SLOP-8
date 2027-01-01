# SLOP-8

**Unofficial firmware for the Alesis MMT-8 MIDI sequencer**, based on the original version 1.11.

### ➜ [Make your firmware file in the browser: SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)

![An MMT-8 running SLOP-8, here version 2.09](slop8_display.jpg)

**Current version: 3.07** (1 January 2027). New: undo, step entry, quantize while recording, swing, and fixes for faults of the original **and of SLOP-8 2.21**. If you use 2.21, please update. [Release notes](https://github.com/ewanuno/SLOP-8/releases)

**Songs on tape are gone** to make room. If you need them, [2.21](https://github.com/ewanuno/SLOP-8/releases/tag/v2.21) still has them.

> [!WARNING]
> This is fresh slop. Initial automated tests indicate that timing and stability are as good as, if not better than, the original. Almost all the known bugs in the original firmware have been fixed, and so have some we discovered ourselves with fuzzing. But still make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware. Only real use will discover all the bugs.

## What it adds

- **Loop recording with overdub.** The original stops at the end of the part. SLOP-8 keeps going and adds to what you played.
- **Drop in and out** of recording as often as you like, without stopping.
- **Change the record track** while recording.
- **Hold ERASE while recording** to take out notes as they come past.
- **Undo and redo** for erase, copy, merge, quantize, transpose, length and step entry.
- **Step entry:** put in notes and chords from a keyboard, step by step.
- **Quantize while recording**, swing, and quantize that moves notes only part of the way.
- **Backwards, rotate**, and transpose while playing.
- **Sync pulses** for other gear from the tape output.
- **Mutes on the bar line**, and mutes stored in each part.
- **Quick parts:** choose a part with one key.
- **Remote control over MIDI:** change parts, tracks, PLAY, STOP, RECORD and more from another device.
- **A question before the memory is erased.**

Songs stay compatible with the original, over MIDI, in both directions.

All new functions on one card:

![Lid card with all new functions](lid_card.png)

## Files

| File | What it is |
|---|---|
| [Manual](SLOP-8_3.07_complete_manual.md) ([PDF](SLOP-8_3.07_complete_manual.pdf)) | The whole MMT-8, with either firmware. You do not need the Alesis manual |
| `SLOP-8_3.07.bps` | The firmware, as a patch for the original ROM |
| `index.html` | The patcher web page. Also works offline: download it and open it |
| `apply_patch.py` | Makes the firmware file from your ROM and the patch (needs Python 3, nothing else) |
| `SLOP-8_3.07_lid_card.pdf`, `..._2_on_A4.pdf` | Quick reference to put under the lid, 20.5 x 8.5 cm. Print the A4 sheet at 100% and cut along the lines |

## Bugs of the original that are fixed

These bugs are in the original firmware 1.11. SLOP-8 fixes them:

- **MIDI input could go dead** when too much data came in at once, until the MMT-8 sent something itself.
- **Impossible MIDI channel:** MIDI CHAN with one digit, then + or – within a second, could set a channel like 227.
- **Frozen display:** pressing RECORD with a part number half typed froze that display.
- **Late MIDI clock and click** at the loop point while recording.

- **All songs lost** after recording dense control changes in a loop, after using another menu while EDIT shows a message, after erasing in empty parts with the memory almost full, or, rarely, right after loading a dump.
- **Memory damaged** by dropping in after EDIT, by notes inserted in a part without a length, or by RECORD + PLAY with FF or REW held.
- **Crash** when PART or SONG is pressed at the same moment as a MIDI byte comes in (very rare).
- **Hanging after STOP** while a lot of MIDI is still waiting to go out.
- **Storing a take could take minutes** with the memory almost full.
- **SysEx:** wrong data on tracks with their own MIDI channel, two messages in a row joined into one, the rest of a track lost after MERGE or LENGTH.

More in the [manual](SLOP-8_3.07_complete_manual.md#if-you-use-the-original-faults-to-avoid).

## Make the firmware file in your browser

**[Open the SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)** and choose your original 1.11 ROM file. Your ROM is not uploaded: the patch is applied on your own computer.

## You need

- an Alesis MMT-8, and a copy of its original ROM, **version 1.11**. The ROM is Alesis's work and is not included here.
- an EPROM programmer and a 27C256 EPROM, or an EPROM emulator

Without the web page, with Python 3:

```
python3 apply_patch.py ORIGINAL.bin SLOP-8_3.07.bps SLOP-8_3.07.bin
```

| | Size | EPROM checksum | SHA-1 |
|---|---|---|---|
| Original 1.11 | 32,768 | 91C7 | `149bc5ea46466537de4074820c66a2296ea43bc1` |
| SLOP-8 3.07 | 32,768 | 721E | `745ac5535da531736f071813b040269afd923fdf` |

The [manual](SLOP-8_3.07_complete_manual.md#installing-slop-8) has the full steps.

## Before you try it

**Save your songs first and keep the original chip.** This was developed with an AI (Claude) and tested on one real MMT-8 and in an emulator. The manual lists what was tested where, and the known limits. Use it at your own risk.

Not made, supported or approved by Alesis. Alesis and MMT-8 are names of their owner.

## Licence

MIT, see [LICENSE](LICENSE). It covers the manual, the script and the changes made for SLOP-8, not the original Alesis firmware.
