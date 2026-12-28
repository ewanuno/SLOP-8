# SLOP-8 2.21: firmware for the Alesis MMT-8

**User manual.** An unofficial firmware for the Alesis MMT-8 MIDI sequencer, based on Alesis version 1.11. This manual covers only what is new or different. For everything else, use the original Alesis manual.

It adds loop recording with overdub, dropping in and out as often as you like, changing the record track while recording, mutes that wait for the bar line, mutes stored in each part, choosing parts with one key, and remote control over MIDI. Songs stay compatible with the original firmware in both directions.

**Warning:** this is fresh slop. We have done extensive automated testing to ensure that timing and stability are as good as, if not better than, the original. The known bugs in the original firmware have been fixed, and so have some we discovered ourselves with fuzzing. But still make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware. Only real use will discover all the bugs. See [Saving and loading songs](#saving-and-loading-songs).

*Not made or supported by Alesis. Use it at your own risk, save your songs first and keep the original chip.*

## Quick reference

| To do this | Press |
|---|---|
| Drop in or out of recording while playing | Tap RECORD |
| Record on another track, while playing or recording | Hold RECORD, press the track key |
| Erase notes while recording | Hold ERASE as they come past |
| Make mutes wait for the bar line | Hold CLICK, PAGE DOWN once, then + / – |
| Choose what mutes do when the part changes | Hold CLICK, PAGE DOWN twice, then + / – |
| Choose a part with one key | Hold CLICK, PAGE DOWN three times, then + for ON |
| Store the current mutes in the part | Hold MIDI CHAN, press RECORD |
| Set the remote control channel | Hold MIDI FILTER, PAGE DOWN once, then + / – |
| Erase the memory | Hold ERASE + PAGE UP + PAGE DOWN while switching on, then press RECORD |
| See the firmware version | Switch on: "SLOP-8 2.21" |

The bar length, mute, quick parts and remote control settings survive power-off. Out of the box, mutes and part selection behave as on the original.

## Loop recording

The original stops recording at the end of the part. This firmware keeps going and adds to what you played.

1. Press PART and choose an empty part.
2. Give it a length: hold LENGTH, type for example `008` (beats), press RECORD, let go.
3. Switch LOOP on.
4. Hold RECORD, press the track you want, let go. The RECORD light is on.
5. Press PLAY. After the count-in, play.

- **First time round** (until the first loop point) your notes **replace** what was on the track.
- **From then on** they are **added**. You hear what is there and play on top.
- STOP ends it. The next PLAY starts by replacing again.

Good to know:
- **Without a length the part does not loop.** It keeps growing until you press STOP.
- While stopped, with RECORD held, pressing the key of the chosen record track again deselects it, as on the original. Then nothing is recorded.
- A note held across the loop point ends there.
- With a lot of notes on the track, a very short note played exactly on the loop point can be stored even shorter. Seen at 200 BPM with 25 ms notes.
- **With less than about 1000 bytes of memory left, recording stops at the loop point**, without a message: the RECORD light goes out. What you recorded so far is kept.
- After STOP the screen shows **STORING... / DON'T SWITCH OFF** while the take is stored: usually only a flash, up to a few seconds when the memory is almost full.
- LOOP is off after power-on.
- Works in part mode only, not in song mode.

**Choosing the next part while recording** (over MIDI, see [Remote control](#remote-control-over-midi)): your take is safe. Recording goes on to the end of the part, then the next part plays. It is not recorded into. A program change during the count-in works the same way: the selected part is still recorded first.

**Recording to an external MIDI clock:** with CLOCK SOURCE at "MIDI & INTERNAL" (the normal setting) the MMT-8 follows the other device, also when its tempo changes. The count-in uses that clock too, so recording starts 4 beats after the other device.

## Dropping in and out

Tap **RECORD** while the MMT-8 plays: recording starts. Tap again: it stops. As often as you like. The RECORD light shows which.

- To start without recording: choose the record track, press STOP so that the RECORD light goes out, then PLAY.
- It acts when you **let go** of RECORD, so a short tap is best.
- Before the first loop point, what you play replaces the old notes between "in" and "out". After it, it is added. Notes outside are never touched.
- After power-on the first empty track is the record track.

## Changing the record track

Hold **RECORD**, press a **track key**, let go. Works while playing, while recording and during the count-in.

| When | What happens |
|---|---|
| While recording | Recording carries on on the new track at once. What you already played stays on the old one |
| While only playing | The track is chosen. Nothing is recorded until you drop in |
| During the count-in | Recording starts on that track and replaces it |

- While playing or recording, notes on the new track are always **added**. Nothing on it is erased.
- Choosing the track that is already the record track does nothing.
- **Press RECORD first.** A track key pressed before RECORD mutes that track, as usual.
- A note you are holding ends at the change and stays on the old track.
- While RECORD is held, only the light of the record track is on.
- Notes you play in the last beat of the count-in, before choosing the track, are lost.

## Erasing notes while recording

While you are recording, hold **ERASE**. Everything on the record track that comes past is erased, until you let go.

- Hold it for one whole loop to empty the track. Hold it briefly to take out a few notes. It works across the loop point too.
- The old notes are silent while they are erased.
- What you play while holding ERASE is recorded, so you can replace a passage. Play nothing and it stays empty.
- In the first pass there is nothing old to erase yet: wait until the part has looped once.
- Another track: hold **RECORD** + its **track key** first, then hold **ERASE**.
- The other tracks are not touched. While only playing, ERASE does nothing. **There is no undo.**

## Mutes on the bar line

Normally a track key mutes at once. It can also wait for the next bar.

Hold **CLICK**, press **PAGE DOWN** once ("MUTE ON NEXT BAR"), then **+** or **–**:

| BAR LENGTH | A track key works |
|---|---|
| OFF | At once, as on the original |
| 01 to 16 | At the next bar line. The number is the beats per bar: 04 for 4/4, 03 for 3/4 |
| END (after 16) | When the part ends or loops |

- A waiting track **flashes**. Press its key again to cancel.
- Several tracks can wait together and change at the same moment.
- STOP carries out waiting mutes at once. While stopped, track keys always work at once.

## Mutes stored in a part

Each part can remember which tracks are muted.

**1. Choose what happens when the part changes.** Hold **CLICK**, press **PAGE DOWN** twice ("ON PART CHANGE"), then **+** or **–**:

| MUTES | Part mode | Song mode |
|---|---|---|
| ORIG | Your mutes stay | Each song step sets the tracks, as on the original |
| KEEP | Your mutes stay | Your mutes stay, the steps' track settings are ignored |
| PART | Each part brings its own stored mutes | The same |

**2. Store them.** In part mode, mute the tracks you want, hold **MIDI CHAN**, press **RECORD**. The screen says "TRACK MUTES STORED IN PART".

- Storing works with any setting, but the mutes are only recalled with **PART**.
- You can still mute by hand. That lasts until the next part change.
- To clear stored mutes: switch all tracks on and store again.
- Erasing, quantizing or re-recording a track, or changing the length, clears the stored mutes of the tracks concerned. Store them again.
- Stored mutes are saved in dumps. The original firmware ignores them and plays all tracks.

## Quick parts

Choose a part with one key instead of two. Hold **CLICK**, press **PAGE DOWN** three times ("QUICK PARTS"), then **+** for ON or **–** for OFF. The setting survives power-off.

| Key | With QUICK PARTS on |
|---|---|
| 0 to 9 | That part in the same ten: from part 15, **7** goes to part 17 |
| + / – | Choose another ten. The screen shows "2-", and nothing changes until you press a digit |

- To get from part 15 to part 23: **+**, then **3**.
- While playing, the part changes when the current one ends. Until then you can choose again.
- A chosen ten stays until you press a digit, go back to the old ten with + / –, open a menu, or press PLAY, STOP or RECORD.
- In song mode the keys work as usual.

## Remote control over MIDI

One MIDI channel controls the MMT-8: **channel 16**, unless you change it. Hold **MIDI FILTER**, press **PAGE DOWN** once ("MIDI CONTROL"), then **+** or **–**: 1 to 16, or OFF.

| Send | Effect |
|---|---|
| Program change 0-99 | Go to that part. While playing: when the current part ends. Some devices count from 1 and show 1-100 |
| Note 36-43 | Track 1-8 on / off |
| Note 44 | PLAY. While playing: start again from the top |
| Note 45 | STOP |
| Note 46 | RECORD: drops in or out while playing. While stopped: ready to record |
| Note 47 | LOOP on / off |
| Note 48 | ECHO on / off |
| Note 49 / 50 | Previous / next part |
| Note 51 | Continue from where it stopped |
| Note 52-59 | Record track 1-8 |

- Notes 36-51 match the 16 pads of many pad controllers.
- **Notes on this channel are never recorded or echoed.** To record MIDI channel 16, move the control channel or set it to OFF.
- If several program changes arrive before the part ends, the last one counts. The screen shows it: "PART 15 NEXT: 16".
- Program changes are ignored in song mode. While stopped with a menu open, they wait until you leave the menu.
- PART, erasing and editing have no MIDI command, on purpose.

## Erasing the memory

1. Hold **ERASE + PAGE UP + PAGE DOWN** while switching on.
2. The screen asks "PRESS RECORD TO ERASE EVERYTHING".
3. **RECORD** erases all parts and songs. **STOP** cancels and starts as usual. Nothing else has any effect.

If the memory is not valid, for example after changing the battery, it is set up without asking.

## Saving and loading songs

Dumps work both ways with the original firmware, over MIDI and by tape.

- **Save over MIDI:** while stopped, hold **TAPE**, press **PAGE DOWN** once ("SEND ALL PARTS & SONGS OUT MIDI"), press **RECORD**.
- **Load over MIDI:** just send the dump to the MMT-8. **It replaces everything at once, without asking.**
- Afterwards it is in song mode on song 99, as on the original. Press PART to get back to the parts.
- Nothing checks a dump while it is loading. A damaged one can damage the memory, as on the original: erase the memory, then send a good one.

Any SysEx program can receive and send the dump. The MMT-8 has no checksum in its dumps, so save twice and compare the two files.

## Installing

You need an EPROM programmer and a **27C256** EPROM (28 pins, 32K). An EPROM emulator that can act as a 27256 works too.

1. **Save all songs** over MIDI or to tape, and check that the dump is complete. The memory may not survive the change.
2. **Make the firmware file.** You need a copy of the original ROM, version 1.11 (32,768 bytes, checksum 91C7), for example read from your own chip. The patch only works on that version. The easiest way is the web page https://ewanuno.github.io/SLOP-8/: choose your ROM file and save the result. Your ROM is not uploaded. Or, in the folder with the downloaded files: `python3 apply_patch.py ORIGINAL.bin SLOP-8_2.21.bps SLOP-8_2.21.bin`. Any other program for BPS patches works too.
3. Write `SLOP-8_2.21.bin` to the EPROM and verify it. Your programmer should show checksum **789F**.
4. Unplug the MMT-8 and open it. Protect the chips from static electricity.
5. Note which way round the original EPROM sits, take it out carefully and **keep it**. If it is soldered in rather than in a socket, leave this to someone with experience.
6. Put the new one in the same way round and check that no pin is bent.
7. Switch on. The screen must show **"SLOP-8 2.21"**.

To go back, put the original chip in again. Songs made with this firmware also play on the original: load them from a dump.

## Switching off

- Safe while nothing happens, while playing and while choosing parts. While recording, the take is lost.
- **With an almost full memory, wait a few seconds after STOP, after choosing a part and after QUANTIZE.** Switched off in those seconds, the memory is often damaged.
- Never switch off while STORING... is on the screen or while a dump is coming in.

This was tested in an emulator. The original behaves the same.

## If something goes wrong

| What you see | Likely reason |
|---|---|
| The part does not loop while recording | LOOP is off, or the part has no length |
| A track went silent | A track key was pressed without RECORD, or before it. Press it again |
| RECORD does nothing after a part change | Recording only works in the part that was selected at PLAY. Press STOP, then PLAY |
| Notes on MIDI channel 16 are not recorded | It is the remote control channel |
| Mutes come back at every part change | MUTES is set to PART |
| A dump does not arrive | Send it again. If the MMT-8 behaves strangely afterwards, erase the memory first |

Known limits:
- While recording, notes already on beat 1 sound slightly late right after the loop point, about 8 ms with a few dozen notes and more with many. Playback is on time.
- When you change the record track, notes of other tracks can be late once: about 14 ms with 72 notes in the part, 55 ms with 400 (measured in the emulator).
- LOOP + QUANTIZE at power-on (the factory self-test) no longer does anything. Its space was needed.

For anything stranger: **press nothing else**, and write down the screen, the lights, the tempo and the part length.

## What each version added

| Version | New |
|---|---|
| **SLOP-8 2.21** | Hold ERASE while recording to erase notes. STORING... message. 12 more faults of the original fixed, see below |
| SLOP-8 2.09 | New name on the startup screen |
| 2.08 | Quick parts |
| 2.07 | RECORD + track key during the count-in chooses the record track |
| 2.06 | Question before the memory is erased |
| 2.05 | The record track changes at once (2.04: at the loop point) |
| 2.03 | MIDI clock and click stay on time at the loop point while recording |
| 2.02 | Mutes on a part change, mutes stored in a part |
| 2.01 | Mutes on the bar line |
| 2.00 | Loop recording, dropping in and out, remote control over MIDI, two faults of the original fixed |

## Bugs of the original that are fixed

These bugs are in the original firmware 1.11. SLOP-8 2.21 fixes them. All but the last two were checked on a real MMT-8 with 2.21; see [What has been tested](#what-has-been-tested).

- **MIDI input could go dead** when too much data came in at once, until the MMT-8 sent something itself.
- **Impossible MIDI channel:** MIDI CHAN with one digit, then + or – within a second, could set a channel like 227.
- **Frozen display:** pressing RECORD with a part number half typed froze that display.
- **Late MIDI clock and click** at the loop point while recording.
- **Memory erased again**: after erasing with ERASE + PAGE UP + PAGE DOWN, the MMT-8 could erase itself again after the first dump or the next power-on. Only if its "memory is valid" mark was damaged or missing, for example with a new battery.
- **Wrong data on a track with its own MIDI channel**: in SysEx every third byte was replaced by the channel, and a controller with value 125 or program number 126 went out on the channel it was recorded on.
- **Songs lost through dense control changes**: more than about 150 control changes a second while recording in a loop could overwrite the "memory is valid" mark. At the next power-on all songs were erased.
- **Hanging after STOP**: pressing STOP while a lot of MIDI was still waiting to go out could hang the MMT-8 until it was switched off.
- **Copying a part to itself with a filter**, for example COPY with ONLY NOTES: could add thousands of events behind the end of the part, or stop with MEMORY IS FULL. QUANTIZE could hang on such a part.
- **EDIT, then dropping in**: after inserting or erasing an event in EDIT, PLAY and then RECORD could damage the memory.
- **Erasing in empty parts**: each time this made an empty part of 98 bytes. With the memory almost full, that could cost all songs.
- **Lost first note**: a note between MIDI CONTINUE and the first MIDI clock was stored where it never plays, and QUANTIZE could hang on it.
- **Storing takes minutes**: a short take in a very long track, with the memory almost full, could take up to 7 minutes to store after STOP (1000 bytes free: 2 minutes). Now at most about 4 seconds. The original shows nothing meanwhile, so it looks as if it hangs: **do not switch off.**
- **FF or REW with RECORD**: change to an empty part while playing, then press RECORD + PLAY while FF or REW is still held: the memory was damaged.
- **Dump lost right after loading**: one MIDI byte, for example a clock, arriving in the wrong 7 microseconds after a dump erased everything that had just been loaded. Rare: about once in 3000 dumps with a clock running at 120 BPM.
- **MIDI CHAN on an empty part while playing** could change one byte of the MIDI output.

## If you still use 2.09

**Please update.** 2.09 has most of the faults above, and it loses songs through dense control changes more often than the original. It also has two faults of its own, fixed in 2.21: sometimes one MIDI clock too many at the loop point, and a change of record track just before the loop point was ignored.

## What has been tested

**On one real MMT-8 with 2.21**, at 120 BPM:

| Test | Result |
|---|---|
| Loop recording, 48 and 235 notes in 3 passes | All notes kept, clock steady at the loop point |
| Hold ERASE while recording, also across the loop point | Exactly those notes gone |
| STORING... message | Shown after STOP, not at loop points |
| Dense control changes, up to 312 a second, while loop recording | Songs intact, also after switching off and on |
| STOP with 8 tracks of dense control changes playing | 12 of 12 answered |
| Control changes at full speed while a take is stored | MIDI input still works |
| Storing a take with 1000 bytes free | 3.5 seconds |
| SysEx, controllers and program changes on tracks with their own MIDI channel | All correct |
| Erasing the memory with a damaged "memory is valid" mark, then loading a dump once | Songs still there, also after switching off and on |
| Copying a part to itself, ONLY NOTES | Exactly twice the notes |
| Inserting a note in EDIT, then PLAY and dropping in | All notes there, nothing else |
| Erasing in 5 empty parts with 330 bytes free | All other parts unchanged, byte for byte |
| REW held, then RECORD + PLAY on an empty part | Memory intact |
| Note between MIDI CONTINUE and the first clock | Recorded and played |
| MIDI CHAN with one digit then +, RECORD with a part number half typed | Correct |

**On the real MMT-8 with earlier versions** (with 2.21 checked again in an emulator, not yet on the MMT-8): dropping in and out, changing the record track, mutes on the bar line with 3 and 4 beats, stored mutes, KEEP, quick parts, playing a song, the question before erasing, remote control, and following an external MIDI clock from 70 to 240 BPM.

**Only in an emulator so far:** the last two faults in the list above, the two faults of 2.09, the other editing functions (merge, quantize, transpose, length, songs), tape, songs with the PART setting, other bar lengths, and its own tempo at values other than 120 and 200. Dumps were exchanged with the original versions 1.08, 1.09 and 1.11 there, in both directions.
