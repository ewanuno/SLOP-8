# SLOP-8

**Unofficial firmware for the Alesis MMT-8 MIDI sequencer**, based on the original version 1.11.

### ➜ [Make your firmware file in the browser: SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)

![An MMT-8 running SLOP-8, here version 2.09](slop8_display.jpg)

**Current version: 2.21** (28 December 2026). It fixes 12 more faults of the original, several of which can cost you your songs. **If you use 2.09, please update.** [What is new](SLOP-8_2.21_manual.md#what-each-version-added)

> [!WARNING]
> This is fresh slop. We have done extensive automated testing to ensure that timing and stability are as good as, if not better than, the original. The known bugs in the original firmware have been fixed, and so have some we discovered ourselves with fuzzing. But still make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware. Only real use will discover all the bugs.

## What it adds

- **Loop recording with overdub.** The original stops at the end of the part. SLOP-8 keeps going and adds to what you played.
- **Drop in and out** of recording as often as you like, without stopping.
- **Change the record track** while recording.
- **Hold ERASE while recording** to take out notes as they come past.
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
| [Manual](SLOP-8_2.21_manual.md) ([PDF](SLOP-8_2.21_manual.pdf)) | How to use and install it |
| `SLOP-8_2.21.bps` | The firmware, as a patch for the original ROM |
| `index.html` | The patcher web page. Also works offline: download it and open it |
| `apply_patch.py` | Makes the firmware file from your ROM and the patch (needs Python 3, nothing else) |
| `SLOP-8_2.21_lid_card.pdf`, `..._2_on_A4.pdf` | Quick reference to put under the lid, 20.5 x 8.5 cm. Print the A4 sheet at 100% and cut along the lines |

## Bugs of the original that are fixed

These bugs are in the original firmware 1.11. SLOP-8 fixes them:

- **MIDI input could go dead** when too much data came in at once, until the MMT-8 sent something itself.
- **Impossible MIDI channel:** MIDI CHAN with one digit, then + or – within a second, could set a channel like 227.
- **Frozen display:** pressing RECORD with a part number half typed froze that display.
- **Late MIDI clock and click** at the loop point while recording.

New in 2.21:

- **All songs lost** after recording dense control changes in a loop, after erasing in empty parts with the memory almost full, or, rarely, right after loading a dump.
- **Memory damaged** by dropping in after EDIT, or by RECORD + PLAY with FF or REW held.
- **Hanging after STOP** while a lot of MIDI is still waiting to go out.
- **Storing a take could take minutes** with the memory almost full. The screen now also says STORING... / DON'T SWITCH OFF.
- **Damaged SysEx** on tracks with their own MIDI channel.
- Copying a part to itself with a filter, the first note after MIDI CONTINUE, and more: see the [full list](SLOP-8_2.21_manual.md#bugs-of-the-original-that-are-fixed).

14 of the 16 fixes in the full list have been checked on a real MMT-8, the other two in an emulator: [test results](SLOP-8_2.21_manual.md#what-has-been-tested).

## Make the firmware file in your browser

**[Open the SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)** and choose your original 1.11 ROM file. Your ROM is not uploaded: the patch is applied on your own computer.

## You need

- an Alesis MMT-8, and a copy of its original ROM, **version 1.11**. The ROM is Alesis's work and is not included here.
- an EPROM programmer and a 27C256 EPROM, or an EPROM emulator

Without the web page, with Python 3:

```
python3 apply_patch.py ORIGINAL.bin SLOP-8_2.21.bps SLOP-8_2.21.bin
```

| | Size | EPROM checksum | SHA-1 |
|---|---|---|---|
| Original 1.11 | 32,768 | 91C7 | `149bc5ea46466537de4074820c66a2296ea43bc1` |
| SLOP-8 2.21 | 32,768 | 789F | `aa0bcf228e590613e5f49c1648dc94c303d7fd45` |

The [manual](SLOP-8_2.21_manual.md#installing) has the full steps.

## Before you try it

**Save your songs first and keep the original chip.** This was developed with an AI (Claude) and tested on one real MMT-8 and in an emulator. The manual lists what was tested where, and the known limits. Use it at your own risk.

Not made, supported or approved by Alesis. Alesis and MMT-8 are names of their owner.

## Licence

MIT, see [LICENSE](LICENSE). It covers the manual, the script and the changes made for SLOP-8, not the original Alesis firmware.
