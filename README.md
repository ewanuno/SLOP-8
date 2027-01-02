# SLOP-8

**Unofficial firmware for the Alesis MMT-8 MIDI sequencer**, based on the original version 1.11.

### ➜ [Make your firmware file in the browser: SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)

![An MMT-8 running SLOP-8, here version 3.12](slop8_display.jpg)

**Current version: 3.12** (1 January 2027). Fixes only: a steadier MIDI clock, a quicker start, and far fewer damaged MIDI messages than 3.07. **If you use 3.07 or 2.21, please update.** [Release notes](https://github.com/ewanuno/SLOP-8/releases)

**Songs on tape are gone** to make room. If you need them, [2.21](https://github.com/ewanuno/SLOP-8/releases/tag/v2.21) still has them.

> [!WARNING]
> This is fresh slop. Initial automated tests indicate that timing and stability are as good as, if not better than, the original. Almost all the known bugs in the original firmware have been fixed, and so have some Claude found with fuzzing. But still make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware. Only real use will discover all the bugs.

## Who made this

**The name is meant literally: this firmware is AI-made.**

- **Claude** (an AI made by Anthropic) analysed the original firmware and wrote all the new code, the tests, the patcher page, the manual, the lid card and these texts. Claude also made many of the detailed design choices.
- **Ewan** started the project and directed the work throughout: set the goals, came up with many of the features and worked out how they should behave, had things changed when they weren't right, and decided what to build, drop and release. Ewan also steered the testing (fuzzing, almost full memory, dense MIDI, stage conditions), supplied and set up the MMT-8 and test gear, and tried versions by hand. Ewan did not write the code.
- **Nobody has checked the code line by line.** It has been tested automatically in an emulator, and partly on one real MMT-8.
- **The original firmware** is Alesis's work.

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
| [Manual](SLOP-8_3.12_complete_manual.md) ([PDF](SLOP-8_3.12_complete_manual.pdf)) | The whole MMT-8, with either firmware. You do not need the Alesis manual |
| `SLOP-8_3.12.bps` | The firmware, as a patch for the original ROM |
| `index.html` | The patcher web page. Also works offline: download it and open it |
| `apply_patch.py` | Makes the firmware file from your ROM and the patch (needs Python 3, nothing else) |
| `SLOP-8_3.12_lid_card.pdf`, `..._2_on_A4.pdf` | Quick reference to put under the lid, 20.5 x 8.5 cm. Print the A4 sheet at 100% and cut along the lines |

## Bugs of the original that are fixed

SLOP-8 3.12 fixes 22 faults of the original firmware 1.11. Those marked **new** are still there in 2.21.

**Lost songs or damaged memory**

1. Dense control changes while loop recording overwrote memory. All songs could be lost.
2. Using another menu while EDIT still showed a message could wipe all songs. **New**
3. Notes put into a part without a length damaged other parts. **New**
4. Erasing in empty parts with the memory almost full could cost all songs.
5. A MIDI byte at the wrong moment right after loading a dump could erase everything (rare).
6. The first dump after erasing the memory could be lost, if the "memory is valid" mark was damaged.
7. Inserting a note in EDIT, then PLAY and dropping in, damaged the memory.
8. RECORD + PLAY with FF or REW held could record into a part that was not open.
9. Copying a part to itself with a filter could produce thousands of junk events.

**Crashes and hanging**

10. PART or SONG pressed just as a MIDI byte arrived could crash it (very rare). **New**
11. STOP could hang with a lot of MIDI waiting to go out.
12. Storing a take could take up to 7 minutes with the memory almost full. Now 3.5 seconds at most.
13. MIDI input went dead after too much data at once, until the MMT-8 sent something itself.
14. RECORD with a part number half typed froze that display.

**Timing and MIDI**

15. MIDI clock and click came late at the loop point after recording: up to 158 ms, measured on a real MMT-8 with 1.11.
16. A note between MIDI CONTINUE and the first clock was stored where it never played.
17. One MIDI byte could be lost as playing ended. **New**
18. MIDI CHAN with one digit, then + or –, could set an impossible channel like 227.
19. MIDI CHAN on an empty part wrote a stray byte into the MIDI output buffer.

**SysEx**

20. Wrong data on tracks with their own MIDI channel.
21. Two messages directly after each other were recorded as one. **New**
22. MERGE and LENGTH could drop the rest of a track after a SysEx message, and erasing or copying one MIDI channel could damage messages. **New**

**How they were checked:** of the 16 older fixes, 15 were checked on a real MMT-8, and number 19 only in an emulator. Of the six new ones, number 2 was partly checked on a real MMT-8, the others only in an emulator.

**Still there from the original:** a MIDI message can now and then go out damaged while MIDI comes in, a note right before STOP can be lost in a part without a length, damaged dumps are not checked, and tape sync pulses can come late at the loop point while recording.

If you stay with the original, the manual says [how to avoid these faults](SLOP-8_3.12_complete_manual.md#if-you-use-the-original-faults-to-avoid).

## Fast testing with One ROM

We used a **[One ROM](https://onerom.org)** ([GitHub](https://github.com/piersfinlayson/one-rom)) in the EPROM socket of our MMT-8. It is an open source ROM replacement that is reprogrammed over USB, so we could load a new version without burning an EPROM or taking out the chip. It also let us switch between the original firmware and SLOP-8 automatically, to compare them on the same machine. Without it we could not have tried nearly as many versions on real hardware. Many thanks to Piers Finlayson and everyone who works on it.

## Make the firmware file in your browser

**[Open the SLOP-8 patcher](https://ewanuno.github.io/SLOP-8/)** and choose your original 1.11 ROM file. Your ROM is not uploaded: the patch is applied on your own computer.

## You need

- an Alesis MMT-8, and a copy of its original ROM, **version 1.11**. The ROM is Alesis's work and is not included here.
- an EPROM programmer and a 27C256 EPROM, or an EPROM emulator. We use a [One ROM](https://onerom.org) (the 28-pin Fire board with USB)

Without the web page, with Python 3:

```
python3 apply_patch.py ORIGINAL.bin SLOP-8_3.12.bps SLOP-8_3.12.bin
```

| | Size | EPROM checksum | SHA-1 |
|---|---|---|---|
| Original 1.11 | 32,768 | 91C7 | `149bc5ea46466537de4074820c66a2296ea43bc1` |
| SLOP-8 3.12 | 32,768 | 9594 | `b1498f1d86dca87cd8e1ce6b54d910206ee54b4b` |

The [manual](SLOP-8_3.12_complete_manual.md#installing-slop-8) has the full steps.

## Before you try it

**Save your songs first and keep the original chip.** The code was written by an AI, see [Who made this](#who-made-this), and tested on one real MMT-8 and in an emulator. The manual lists what was tested where, and the known limits. Use it at your own risk.

Not made, supported or approved by Alesis. Alesis and MMT-8 are names of their owner.

## Licence

MIT, see [LICENSE](LICENSE) and [NOTICE](NOTICE). It covers the manual, the script and the changes made for SLOP-8, not the original Alesis firmware. The code, the script and the manual were written by an AI (Claude).
