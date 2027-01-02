# Alesis MMT-8 with SLOP-8 3.12: the complete manual

This manual covers the whole MMT-8. It replaces the Alesis manual: it describes the **SLOP-8 firmware**, says where the original firmware works differently, and corrects the mistakes in the Alesis manual.

**How to read it**

- The text describes **SLOP-8 3.12**. A heading marked **(SLOP-8)** is a function the original does not have.
- If nothing else is said, the original does the same.

> **Original:** a box like this says how the original firmware 1.11 behaves. If you have the original, read these.

> **Correction:** the Alesis manual is wrong here. This says what the MMT-8 really does, with either firmware.

The startup screen shows which firmware you have: `VERSION 1.11` is the original, `SLOP-8 3.12` is the one described here. [Other SLOP-8 versions](#which-version-has-what) lack some functions.

**Warning:** this is fresh slop. Initial automated tests indicate that timing and stability are as good as, if not better than, the original. Almost all the known bugs in the original firmware have been fixed, and so have some Claude found with fuzzing. But still make sure you make backups of anything important before a show and have a way of loading backups onstage, just like you would with the standard firmware. Only real use will discover all the bugs. See [What has been tested](#what-has-been-tested).

**Who made this**

**The name is meant literally: this firmware is AI-made.**

- **Claude** (an AI made by Anthropic) analysed the original firmware and wrote all the new code, the tests, the patcher page, the manual, the lid card and these texts. Claude also made many of the detailed design choices.
- **Ewan** started the project and directed the work throughout: set the goals, came up with many of the features and worked out how they should behave, had things changed when they weren't right, and decided what to build, drop and release. Ewan also steered the testing (fuzzing, almost full memory, dense MIDI, stage conditions), supplied and set up the MMT-8 and test gear, and tried versions by hand. Ewan did not write the code.
- **Nobody has checked the code line by line.** It has been tested automatically in an emulator, and partly on one real MMT-8.
- **The original firmware** is Alesis's work.

**Contents**

1. [What SLOP-8 adds](#1-what-slop-8-adds)
2. [The basics](#2-the-basics)
3. [Playing parts](#3-playing-parts)
4. [Recording](#4-recording)
5. [Muting tracks](#5-muting-tracks)
6. [Changing parts and tracks](#6-changing-parts-and-tracks)
7. [Editing single notes](#7-editing-single-notes)
8. [Songs](#8-songs)
9. [Tempo, click and sync](#9-tempo-click-and-sync)
10. [MIDI](#10-midi)
11. [Memory and backups](#11-memory-and-backups)
12. [If something goes wrong](#12-if-something-goes-wrong)
13. [Changing from the original, and back](#13-changing-from-the-original-and-back)

## 1. What SLOP-8 adds

| Function | Keys |
|---|---|
| [Loop recording](#loop-recording): recording goes on when the part loops, and adds | LOOP on, RECORD, PLAY |
| [Drop in and out](#dropping-in-and-out) as often as you like while playing | Tap RECORD |
| [Change the record track](#changing-the-record-track) while playing or recording | Hold RECORD, press the track key |
| [Erase while recording](#erasing-while-recording) | Hold ERASE |
| [Quantize while recording](#quantize-while-recording-slop-8) | Hold QUANTIZE, PAGE DOWN once, + |
| [Step entry](#step-entry-slop-8): notes from a keyboard, step by step | EDIT, track key, RECORD |
| [Swing](#swing-slop-8), also while recording | Hold QUANTIZE, PAGE DOWN twice, + / – |
| [Quantize strength](#quantize): move notes only part of the way | Hold QUANTIZE, PAGE DOWN three times, + / – |
| [Backwards and rotate](#backwards-and-rotate-slop-8) | Hold QUANTIZE, PAGE UP, RECORD |
| [Transpose while playing](#transpose) | Hold TRANSPOSE, RECORD |
| [Undo](#undo-slop-8) and redo | Hold COPY, press ERASE |
| [Live mutes](#live-mutes-slop-8) that wait for the bar line or the end of the part | Hold CLICK, PAGE DOWN once, + / – |
| [Saved mutes](#saved-mutes): a part can remember its muted tracks | Hold MIDI CHAN, press RECORD |
| [Quick parts](#quick-parts-slop-8): choose a part with one key | Hold CLICK, PAGE DOWN three times, + |
| [Remote control](#remote-control-slop-8) over MIDI | Hold MIDI FILTER, PAGE DOWN once, + / – |
| [Sync pulses](#sync-pulses-slop-8) for other gear | Hold TAPE, + / – |
| [A question before the memory is erased](#erasing-the-memory) | |

**Gone:** saving songs to tape and loading them from tape. Syncing to tape still works. The factory self-test (LOOP + QUANTIZE while switching on) is gone too.

Out of the box, mutes and part selection work as on the original.

## 2. The basics

![Front panel of the MMT-8](src/panel.svg)

**Tracks, parts, songs**

- A **part** has 8 **tracks** and a length in beats (quarter notes). There are 100 parts, 00 to 99.
- A **song** is a list of up to 255 **steps**. Each step plays one part, with the tracks you choose. There are 100 songs, 00 to 99.
- A track can hold notes and other MIDI data on several MIDI channels at once.
- There is room for about 11,000 notes in all. Wheels, pedals and aftertouch use room too.
- Everything is kept when you switch off.

A beat is divided into 96 steps. The display writes positions as `beat/step`: `003/48` is halfway through beat 3.

**The keys**

- **Most keys open a menu only while you hold them down.** Hold ERASE, for example, make your choices, then let go.
- In the menus, **RECORD means "do it"**. Let go without pressing RECORD and nothing is changed. For simple settings (tempo, click, clock, MIDI filter) it is not needed.
- **PAGE UP** goes to the next page or field, **PAGE DOWN** to the one before. After the last one comes the first again.
- **+** and **–** change a value one by one. Or type it with the number keys: always **all** digits, so `05` for 5, and `008` for a length of 8.
- After the first digit the MMT-8 waits about two seconds for the next. Then it goes back to the old value.
- After switching on, the startup screen goes away by itself after a second or two.

These work while the MMT-8 plays: TEMPO, CLICK, MIDI FILTER, MIDI CHAN, EDIT, LOOP, MIDI ECHO and the track keys. PART, SONG and the other menus work only when it is stopped.

**Connections**

| Jack | For |
|---|---|
| MIDI IN | From your keyboard or another sequencer |
| MIDI OUT | To your sound modules |
| MIDI THRU | An exact copy of MIDI IN |
| FOOTSWITCH | Start and stop |
| CLICK OUT | The metronome |
| TAPE IN / OUT | Tape sync, and [sync pulses](#sync-pulses-slop-8) |

The footswitch starts from the beginning, or stops. Plug it in before you switch on, and do not press it while switching on: the MMT-8 then finds out by itself which kind it is.

## 3. Playing parts

### Choosing a part

1. Press **PART**. Its light comes on: `SELECT PART 00`.
2. Type two digits, or use + and –. After 99 comes 00.

The second line shows the name, or `EMPTY PART`.

While a part plays, you can choose the next one: `PART 01 NEXT: 05`. It starts when the current part ends. Until then you can choose again.

> **Correction:** the Alesis manual says that a new part switches all tracks on. It does not: a muted track stays muted.

### Quick parts (SLOP-8)

Choose a part with **one** key. Hold **CLICK**, press **PAGE DOWN** three times (`QUICK PARTS`), then **+** for ON or **–** for OFF. The setting survives power-off.

| Key | With QUICK PARTS on |
|---|---|
| 0 to 9 | That part in the same ten: from part 15, **7** goes to part 17 |
| + / – | Choose another ten. The display shows `2-`, and nothing changes until you press a digit |

- From part 15 to part 23: **+**, then **3**.
- A chosen ten is forgotten when you go back to the old ten, open a menu, or press PLAY, STOP or RECORD.
- In song mode the keys work as usual.

### Starting, stopping, moving

| Key | What it does |
|---|---|
| **PLAY** | Starts from the beginning, also while playing |
| **STOP / CONTINUE** | Stops. Press it again to go on from the beginning of that beat. Held notes sound again |
| **>>** / **<<** | Forwards / backwards, beat by beat. Hold it to go on. Also while stopped: then press STOP / CONTINUE to play from there |
| **LOOP** | On: the part or song starts again when it ends. Off after switching on |

**STOP while stopped starts playing.** This also happens when a part has just ended by itself.

**Going straight to a beat:** hold **>>** or **<<**, type three digits, let go. While stopped, press STOP / CONTINUE afterwards.

### Track keys

A track key switches the track on or off. Light on = you hear it. More in [Muting tracks](#5-muting-tracks).

## 4. Recording

### A first recording

1. Press **PART** and choose an empty part.
2. Give it a length: hold **LENGTH**, type for example `008`, press **RECORD**, let go.
3. Press **RECORD**. Its light comes on. In an empty part the MMT-8 chooses track 1.
4. Press **PLAY**. The display counts down four beats. Then play.

Recording ends when the part ends, or when you press STOP. With LOOP on it goes on: see [Loop recording](#loop-recording).

**Without a length** (step 2 left out), the part grows until you press STOP. That sets the length, rounded to the nearest beat. Such a part does not loop until you stop.

### Choosing the track

Hold **RECORD**. The lights show the tracks:

| Light | Meaning |
|---|---|
| On | Will be recorded |
| Flashing | Empty |
| Off | Has something in it |

Press a track key to choose another track, then let go of RECORD.

- **Check that the RECORD light is on.** The key of the track that is chosen already switches recording **off**. Tap RECORD to switch it on again.
- **A new take on a track replaces the old one.** Notes on the other tracks stay.
- If the MMT-8 chose the track, the next take goes to the next empty track. If **you** chose it, it stays until you choose another track or another part.
- If all 8 tracks are used, none is chosen. Choose one yourself.
- STOP switches the RECORD light off, and the MMT-8 remembers the track.

Songs cannot be recorded, only parts.

### Loop recording

With LOOP on and a part that has a length, recording does not stop at the end.

- **First time round** your notes **replace** what was on the track. You do not hear the old notes. If you stop in the middle, the old notes behind that point are still there.
- To keep the old notes, record on another track, then join the two with MERGE.
- **From then on** they are **added**: you hear what is there and play on top.
- STOP ends it. For the next take, tap RECORD, then PLAY. It starts by replacing again.
- A note held across the loop point ends there.

> **Original:** recording stops at the loop point. The RECORD light goes out and the part plays on.

You can choose the next part while recording. Recording goes on to the end of the part, then the next part plays. It is not recorded into.

### Dropping in and out

Tap **RECORD** while the MMT-8 plays: recording starts. Tap again: it stops. The light shows which.

- To start without recording: choose the track, press STOP so that the RECORD light goes out, then PLAY.
- It acts when you **let go** of RECORD.
- **The first time you drop in, the old notes are erased** from "in" to "out", or until the part loops, **even if you play nothing**. Once recording has gone through the loop point, notes are added.
- Notes outside are never touched.
- After a change to another part while playing, RECORD does nothing. Press STOP, then PLAY.

> **Original:** you can drop in only once each time round, and it acts when you press the key. PLAY, >> and << also end the recording (in SLOP-8 too).

### Changing the record track

Hold **RECORD**, press a **track key**, let go.

| When | What happens |
|---|---|
| While recording (SLOP-8) | Recording carries on on the new track at once |
| While only playing (SLOP-8) | The track is chosen. Nothing is recorded until you drop in |
| During the count-in (SLOP-8) | Recording starts on that track and replaces it |
| While stopped | See [Choosing the track](#choosing-the-track) |

- While playing or recording, notes on the new track are always **added**.
- **Press RECORD first.** A track key pressed before RECORD mutes that track.
- A note you are holding ends at the change and stays on the old track.
- Notes played in the last beat of the count-in, before you choose the track, are lost.

> **Original:** choose the track before you press PLAY. While playing, the track keys only mute.

### Erasing while recording

**SLOP-8 only.** While recording, hold **ERASE**. The old notes on the record track are erased as they come past, until you let go.

- Hold it for one whole round to empty the track, or briefly to take out a few notes.
- In the first round there is nothing to erase: recording replaces anyway.
- What you play meanwhile is recorded, so you can replace a passage.
- The other tracks are not touched. While only playing, ERASE does nothing.
- There is no undo for this.

### Quantize while recording (SLOP-8)

While stopped, hold **QUANTIZE** and press **PAGE DOWN** once: `IN RECORD: OFF`. **+** switches it ON, **−** OFF. The setting survives power-off.

- It uses the grid of the QUANTIZE menu (`QUANTIZE TO 1/16`).
- While you play you hear your own timing. From the next round on you hear the quantized notes.
- Notes keep their length. A note played just before the loop point goes to beat 1.
- With very dense MIDI, some notes are stored as played.

> **Original:** quantize afterwards, with the [QUANTIZE menu](#quantize).

### What is recorded

Hold **MIDI FILTER**, choose a page with PAGE UP, switch with **+** (on) and **–** (off):

| Page | Out of the box |
|---|---|
| NOTES | On |
| PITCH BEND | On |
| AFTER TOUCH | **Off** |
| CONTROLLERS | On. Only 0 to 121 are recorded |
| PROG CHANGE | On |
| SYSTEM EXCL | **Off**. After the loop point, while notes are added, SysEx is not recorded even if this is on |
| RECORD ON MIDI CHANNEL | ALL. Or 01 to 16: only that channel is recorded. 00 = ALL |
| MIDI CONTROL (SLOP-8) | See [Remote control](#remote-control-slop-8) |

What is switched off is not echoed either. Polyphonic aftertouch is never recorded.

> **Correction:** the Alesis manual's page about problems says aftertouch and SysEx are not recorded because their filters are "enabled". They must be **ON** to be recorded.

### Limits while recording

- At most 32 notes can be held down at once.
- With less than about 1000 bytes of memory left, loop recording stops at the loop point. What you recorded is kept. The display then says `MEMORY IS FULL`.
- After a long take the display may show `DON'T SWITCH OFF` for a moment. Wait until it is gone.

> **Original:** it shows nothing while it stores. With the memory almost full, this can take **minutes**. It has not crashed: do not switch off.

## 5. Muting tracks

There are two kinds of mutes. **Live mutes** are made with the track keys. **Saved mutes** are stored in a song or a part.

### Live mutes (SLOP-8)

Normally a track key works at once. You can make it wait, so that the change falls on the beat.

Hold **CLICK**, press **PAGE DOWN** once (`LIVE MUTES:`), then **+** or **–**:

| Display | A track key works |
|---|---|
| `AT ONCE` | At once, as on the original |
| `AT END OF PART` | When the part ends or loops |
| `EVERY 04 BEATS` (01 to 16) | At the next bar line. 04 for 4/4, 03 for 3/4 |

**Example:** choose `EVERY 04 BEATS`. While a part plays, press track 3 somewhere in the bar. Its light **flashes**, and the track plays on. On the next beat 1 it goes silent.

- **Flashing = waiting.** Press the key again to cancel.
- Press several track keys, and they all change together.
- STOP carries out waiting mutes at once. While stopped, track keys always work at once.

### Saved mutes

**In a song**, every step remembers which tracks are on. See [Songs](#8-songs).

**In a part (SLOP-8):** in part mode, mute the tracks you want, hold **MIDI CHAN**, press **RECORD**: `TRACK MUTES STORED IN PART`.

Then choose which saved mutes are used. Hold **CLICK**, press **PAGE DOWN** twice (`SAVED MUTES:`), then **+** or **–**:

| Display | When a new part or step starts | A mute made by hand lasts |
|---|---|---|
| `FROM SONG` | Each song step sets the tracks, as on the original. With single parts nothing changes | In a song: until the next step |
| `FROM PART` | Each part brings its own mutes. A part without any switches all tracks on | Until the next part or step |
| `IGNORED` | Nothing changes | Until you change it |

- To clear stored mutes: switch all tracks on and store again.
- Recording something on a track, erasing or quantizing it, or changing the length also clears the stored mute of the tracks concerned.
- Both mute settings survive power-off.

> **Original:** it always works like `FROM SONG`. It ignores mutes stored in parts and plays all tracks.

## 6. Changing parts and tracks

These menus work while stopped, in part mode. All of them: **hold the key, choose, press RECORD, let go.**

**Which tracks?** When you open ERASE, QUANTIZE or TRANSPOSE, all track lights are on: the whole part. Press a track key to choose only that track. Press more to add them, or again to take them away.

### Undo (SLOP-8)

Hold **COPY**, press **ERASE**: `UNDO: PART 05`. The same again brings the change back (redo).

- It takes back the **last** QUANTIZE, ERASE, COPY, MERGE, TRANSPOSE or LENGTH, including BACKWARDS and ROTATE, and everything entered in one go with [step entry](#step-entry-slop-8). One step only.
- Not: recording, TRANSPOSE while playing, changes to single notes in EDIT, names, MIDI channels, songs.
- What you recorded in the part **after** the change goes away with the undo. Redo brings it back.
- The old state is kept in **part 99**, named `BUFFER PART 05`. If part 99 holds your own music, it is never touched and there is no undo: `PART 99 IN USE: ERASE FOR UNDO`. To use undo from then on, copy your part 99 somewhere else and erase it.
- With little memory left there is no undo; COPY + ERASE then shows `NO ROOM FOR UNDO`. Erasing part 99 gives its memory back.

> **Original:** there is no undo. Copy the part to an empty part number before you change it.

### LENGTH

Hold **LENGTH**: the length in beats. Type three digits, or use + and –. Press **RECORD**: `LENGTH CHANGED`.

- **Shorter:** what is behind the new end is erased. A note that sounds across it is cut.
- **Longer:** silence is added.
- **At the front:** set the length, then press PAGE UP or PAGE DOWN: `CHANGES PART TOP`. Beats are now added or removed at the beginning.

> **Correction:** the length can be 001 to 682. The Alesis manual says 000 is possible, but 000 gives 1 beat.

### ERASE

Hold **ERASE**, press **RECORD**: the whole part is erased. Press track keys first to erase only those tracks.

To erase only one kind of data, choose it with PAGE UP before RECORD: ONLY NOTES, PITCH BEND, AFTERTOUCH, CONTROLLERS, PROGRAM CHANGES, SYSTEM EXCLUSIVE, or one MIDI channel, 1 to 16.

The tracks keep their MIDI channel setting.

### COPY

Hold **COPY**: `COPY FROM PART 01 TO PART 01`. The track keys choose **from** (light on) and **to** (flashing). The number keys choose the part to copy to.

| To copy | Do this while holding COPY |
|---|---|
| A part to an empty part | Type the number, RECORD |
| A part to the end of another | Type the number, RECORD. The other part gets longer |
| A part to its own end, so that it is twice as long | RECORD |
| A track to another track | From-track, to-track, RECORD |
| A track to another part | From-track, number, to-track, RECORD. No to-track = the same track number |

- **Copying a track replaces what was on the other track. Copying a part adds to the other part.**
- When a part is added to another, the MIDI channel settings of the other part count.
- A track copied to an empty track takes its MIDI channel setting along.
- PAGE UP chooses one kind of data, as in ERASE. For example, `COPY ONLY NOTES` with a from-track and RECORD copies a track to itself and so removes everything but the notes.

### MERGE

Puts two tracks together. Hold **MERGE**, press the first track, then the second, then **RECORD**: `TRACKS MERGED TO SECOND TRACK`. The first track stays as it is.

The notes keep the channels they were sent on. The second track is then set to UNCHANGED.

### QUANTIZE

Moves notes to the nearest line of a grid. Hold **QUANTIZE**, choose the grid with + and – or a number key, then press **RECORD**.

| Key | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| Grid | 1/2 | 1/4 | 1/6 | 1/8 | 1/12 | 1/16 | 1/24 | 1/32 | 1/48 | 1/64 |

1/6, 1/12, 1/24 and 1/48 are triplets.

> **Correction:** the Alesis manual says key 0 is 1/2 and key 9 is 1/64. The table above is right. The CLICK menu uses the same keys.

PAGE UP chooses what is moved:

| Page | Start of the note | End of the note |
|---|---|---|
| NOTE START | Moved | Stays, so the length changes |
| NOTE START & END | Moved | Moved to the grid too |
| NOTE END | Stays | Moved |
| KEEP DURATION | Moved | Moves along, the length stays |

Only notes are moved, not controllers or other data.

**Strength (SLOP-8):** hold QUANTIZE, press **PAGE DOWN** three times: `STRENGTH: 100%`. With + and – choose 100, 75, 50 or 25 %: how much of the way to the grid the notes move. It stays when you switch off. It works on finished parts; [quantize while recording](#quantize-while-recording-slop-8) always goes all the way.

### Swing (SLOP-8)

Hold **QUANTIZE**, press **PAGE DOWN** twice: `SWING: 50%`. Choose 50 to 75 % with + and –. It says where the second note of each pair falls: 50 % is straight, 66 or 67 % is a triplet feel.

- It works on the grids 1/8 and 1/16. Other grids show `--` and stay straight.
- QUANTIZE and quantize while recording both use it. It stays when you switch off.
- RECORD does nothing on this page: go to one of the quantize pages first.

### Backwards and rotate (SLOP-8)

While stopped, hold **QUANTIZE**, press **PAGE UP** until the page appears, choose the grid and the tracks, then press **RECORD**.

| Page | What it does |
|---|---|
| BACKWARDS NOTES | Plays the grid steps in the opposite order: 1 2 3 4 becomes 4 3 2 1. Only notes |
| BACKWARDS ALL | The same with pitch bend, controllers and aftertouch. Program changes and SysEx stay |
| ROTATE LATER / EARLIER | Moves everything by one grid step. What goes past the end comes in at the other side |

[Undo](#undo-slop-8) takes them back. With too little memory nothing is changed, and `MEMORY IS FULL` is shown.

### TRANSPOSE

Hold **TRANSPOSE**, type the semitones (two digits) or use + and –. PAGE UP or PAGE DOWN changes between UP and DOWN. Press **RECORD**.

Notes that would be too high or too low are moved back by octaves. Take care with drum tracks: leave them out with the track keys.

**While a part plays (SLOP-8):** the same keys. Switch LOOP on first: when a part ends, the MMT-8 closes any open menu. You hear it from the next notes on, and the change is stored in the part. The track you are recording on is left alone. It does not work in song mode. Undo does not take it back: transpose the other way instead. In parts with many notes the playing can lag once, by about 6 ms for every 100 notes.

> **Original:** TRANSPOSE only works while stopped.

### MIDI CHAN

Hold **MIDI CHAN**, press a track key, then choose with + and – or two digits:

- **UNCHANGED** (00): the notes are sent on the channels they were recorded on.
- **01 to 16**: everything on this track is sent on that channel.

It takes effect at once. The recorded channels are not lost: go back to UNCHANGED and they return. You can set it before you record. The setting stays when you record or erase the track.

### NAME

Hold **NAME**. + and – choose a character, PAGE UP moves right, PAGE DOWN moves left. Number keys enter digits. Press **RECORD** to store it. In song mode it names the song. Empty parts and songs cannot be named.

## 7. Editing single notes

### EDIT

While stopped, choose a part, press **EDIT**, then a **track key**. The part must not be empty: give it a length first.

`003/48: C3 100` / `001/00 CHAN 01` means: a note on beat 3, step 48, C3, loudness 100, 1 beat long, on channel 1. C3 is MIDI note 60.

| Key | |
|---|---|
| **>>** / **<<** | Next / previous event. At the end: `END OF TRACK` |
| **PAGE UP** / **PAGE DOWN** | Next / previous field: beat, step, note, loudness, length in beats, length in steps, channel |
| **+ / –** and digits | Change the field. The change is stored at once |
| Track key | Another track |
| Hold **ERASE**, press **RECORD** | Erase this event. Nothing else moves |
| Hold **COPY**, press **RECORD** | Insert a note here: C3, loudness 64, 1 beat, channel 1. Then change it |
| **PLAY** | Play the part and show the events as they pass |
| **EDIT** again | Leave |

Hold COPY and press PAGE UP before RECORD to insert something else: pitch bend, aftertouch, controller, program change.

- Pitch bend goes from –8192 to +8191. For negative values use – until you are below zero, then type.
- If the track has its own MIDI channel, the channel recorded in the event is shown in brackets.
- SysEx can be looked at, but not inserted. `SYSX END` stands between two messages that follow each other directly. Leave it there, or they become one.
- **Undo does not work for these changes.**

### Step entry (SLOP-8)

Put in notes and chords from a MIDI keyboard, one step at a time.

1. While stopped, choose a part. A new part needs a length first.
2. Press **EDIT**, then a **track key**.
3. Press **RECORD**. The display shows the position and the step size: `STEP 001/00 1/16`. The second line shows notes that are already there.
4. Play a note or a chord. When all keys are up, it is stored and the next step comes.
5. Press **RECORD** again to go back to EDIT, or **EDIT** to leave.

| Key | In step entry |
|---|---|
| **>>** | A rest: next step |
| **>>** with keys down | Makes the notes one step longer (`x02`, `x03` ...). **<<** makes them shorter again |
| **<<** | Back one step |
| **+ / –** | Step size. It is the grid of the QUANTIZE menu, so quantize uses it afterwards too |
| **ERASE + RECORD** | Erases the notes of this step |
| Track key | Goes on on another track, at the same position |
| **COPY + ERASE** | Undoes everything since you pressed RECORD, and leaves EDIT |

- Steps are always straight, also when [swing](#swing-slop-8) is set. For swing, press QUANTIZE afterwards.
- Notes are added. Only the same note on the same channel at the same place is replaced.
- A note is as long as its steps, however long you hold the key. Loudness and channel are as played.
- It starts at the event EDIT was showing. After the last step it goes on at beat 1.
- PLAY and STOP / CONTINUE leave step entry and play the part. After STOP you are back in EDIT. To undo then, press EDIT first to close it: in EDIT, COPY inserts a note.
- With MIDI ECHO on you hear what you play. Pedals and wheels are not stored. At most 16 keys at once.

> **Original:** notes from a keyboard are ignored in EDIT. Insert them with COPY + RECORD and change them.

## 8. Songs

### Making a song

1. Press **SONG** and choose a song number.
2. Press **EDIT**: `EDIT SONG 00 / STEP 01 PART`.
3. Type the part number for this step. Switch off the tracks you do not want in this step.
4. Press **>>** for the next step, and so on.
5. Press **EDIT** to leave.

- A new step starts with the same tracks as the step before.
- **Insert a step:** hold **COPY**, choose the part, press **RECORD**.
- **Erase a step:** hold **ERASE**, press **RECORD**.
- Go to a step with **>>** and **<<**.

### Playing a song

PLAY starts at the first step: `SONG 01 STEP 001 / PART 01 BEAT 002`. The song stops at the end, or starts again with LOOP on. STOP / CONTINUE, >> and << work as with parts. Going straight to a beat works inside the current step.

- The track keys mute as usual. In song mode this is not stored, and the next step sets the tracks again (unless [SAVED MUTES](#saved-mutes) says otherwise).
- While a song plays you cannot choose another song.

### More song functions

All while stopped, in song mode:

| To do this | Keys |
|---|---|
| Store the tempo in the song | Hold TEMPO, set it, press **RECORD**. Without RECORD it is forgotten when you choose another song |
| Name it | Hold NAME, see [NAME](#name) |
| Copy it to the end of another song, or to an empty one | Hold COPY, type the number, RECORD |
| Make it twice as long | Hold COPY, RECORD |
| Erase it | Hold ERASE, RECORD. The parts stay |
| Shift tracks in time | Hold **QUANTIZE**: `SHIFT TRACK TIME`. Choose the track, then –48 to +48. 96 = one beat. For sounds that start late. It counts for **all** songs |

## 9. Tempo, click and sync

### TEMPO

Hold **TEMPO**, type three digits or use + and –: 20 to 255 beats per minute. It works at once, also while playing. Parts have no tempo of their own. Songs can: see above.

### CLICK

Hold **CLICK**. PAGE UP goes through:

| Page | Out of the box |
|---|---|
| CLICK VALUE: how often it clicks. Keys as in [QUANTIZE](#quantize) | 1/4 |
| RECORD CLICK: click while recording | On |
| PLAY CLICK: click while playing | Off |
| COUNT DOWN: beats before recording, 00 to 99. 00 = none | 04 |
| QUICK PARTS, SAVED MUTES, LIVE MUTES (SLOP-8) | |

### CLOCK: who gives the tempo

Hold **CLOCK**. Keys 1, 2, 3 or + and – choose the source:

| CLOCK SOURCE | PLAY key | MIDI start from another device |
|---|---|---|
| **1** `MIDI & INTERNAL` (normal) | Plays at its own tempo | Follows the other device |
| **2** `INTERNAL ONLY` | Plays at its own tempo | Starts at its own tempo if AUTO START is on. Otherwise ignored |
| **3** `TAPE SYNC IN` | AUTO START off: waits for the tape | Ignored |

PAGE UP and PAGE DOWN lead to `AUTO START` and `MIDI CLOCK OUT`. Both are ON out of the box.

> **Correction:** with TAPE SYNC IN and AUTO START **on**, PLAY does not wait for the tape, as the Alesis manual says: it stops again after a moment. With AUTO START on, just start the tape.

**Recording to an external clock:** the count-in uses that clock too. So recording starts 4 beats after the other device.

As a master, the MMT-8 sends start, stop, continue, song position and clock. It sends no clock during the count-in.

### Sync to tape

**Record the sync tone:** connect TAPE OUT to one track of the recorder. Set the tempo first: it cannot be changed later. Press PLAY to set the level (about 0 VU), stop, start recording, press PLAY and let the whole song run.

**Play from tape:** connect that track to TAPE IN, choose CLOCK SOURCE 3 with AUTO START on, and start the tape from the beginning. If the tone stops, the MMT-8 stops.

Use no noise reduction or EQ on that track. SYNC OUT must be at 96 (see below).

### Sync pulses (SLOP-8)

TAPE OUT can send slower pulses for other gear. Hold **TAPE**: `SYNC OUT (TAPE): 96 PULSES / BEAT`. Choose 96, 24, 4, 2 or 1 per beat with **–** and **+**. The setting survives power-off.

- 96 is the tape sync of the original.
- 2 per beat is what many small synths and drum machines expect.
- **The jack gives only about half a volt**, made for a tape recorder. Most sync inputs need more: use an amplifier or a level converter. Not yet measured on a real MMT-8.

> **Original:** always 96 per beat.

## 10. MIDI

### MIDI ECHO

With **MIDI ECHO** on, what comes in at MIDI IN goes out at MIDI OUT, so that you hear your keyboard through your sound modules. Connect the keyboard to MIDI IN and switch its own sounds off if you hear every note twice.

- When the RECORD light is on and the record track has its own MIDI channel, your playing goes out on **that** channel.
- SysEx and polyphonic aftertouch are not echoed.

### Remote control (SLOP-8)

One MIDI channel controls the MMT-8: **channel 16** out of the box. Hold **MIDI FILTER**, press **PAGE DOWN** once (`MIDI CONTROL`), then **+** or **–**: 01 to 16, or OFF.

| Send | Effect |
|---|---|
| Program change 0-99 | Go to that part. While playing: when the current part ends |
| Note 36-43 | Track 1-8 on / off |
| Note 44 | PLAY |
| Note 45 | STOP |
| Note 46 | RECORD |
| Note 47 | LOOP on / off |
| Note 48 | ECHO on / off |
| Note 49 / 50 | Previous / next part |
| Note 51 | Continue |
| Note 52-59 | Record track 1-8 |

- **Notes on this channel are never recorded or echoed.** To record MIDI channel 16, choose another control channel or OFF.
- Some devices count programs from 1: then send 1 for part 00.
- If several program changes arrive, the last one counts. In song mode they are ignored.
- Erasing and editing have no MIDI command, on purpose.

> **Original:** it has no remote control. It follows MIDI start, stop, continue, song position and clock, SLOP-8 too.

### MIDI table

| | Sent | Received |
|---|---|---|
| Channels | 1-16 | 1-16 |
| Notes | 0-127 | 0-127 |
| Loudness, note on | Yes | Yes |
| Loudness, note off | No | No |
| Aftertouch: channel / single keys | Yes / no | Yes / no |
| Pitch bend | Yes | Yes |
| Controllers | 0-121 | 0-121 |
| Program change | 0-127 | 0-127 |
| SysEx | Yes | Yes |
| Song position | Yes | Yes |
| Song select, tune request | No | No |
| Clock, start, stop, continue | Yes | Yes |
| Active sensing, reset | No | No |

After STOP, the MMT-8 sends "sustain pedal off" on all channels.

## 11. Memory and backups

**How much is left?** Hold **RECORD** and **LENGTH**: `REMAINING MEMORY`.

`MEMORY IS FULL` can come while there is still some memory. Before a change, the MMT-8 needs room for a second copy of the part.

### Backup over MIDI

**Save:** start recording SysEx on your computer. While stopped, hold **TAPE**, choose `SEND ALL PARTS & SONGS OUT MIDI` with **PAGE DOWN**, press **RECORD**.

**Load:** send the file to the MMT-8. **It replaces all parts and songs at once, without asking.** Never switch off while it is coming in. Do not send any other MIDI, such as clock, at the same time.

Afterwards the MMT-8 is in song mode on song 99, which is empty. Press PART or choose your song.

Backups work both ways between SLOP-8 and the original.

### Songs on tape

SLOP-8 3.12 cannot save to tape or load from it. **Old tapes:** load them with the original firmware or with SLOP-8 2.21, then make a backup over MIDI. That works with every version.

> **Original and SLOP-8 2.21:** hold TAPE and choose with PAGE UP: SAVE ALL PARTS & SONGS TO TAPE, CHECK TAPE DATA FOR ERRORS, LOAD ALL PARTS & SONGS, LOAD ONE PART or LOAD ONE SONG. Press RECORD. Always check a tape after saving. STOP breaks off; after a broken-off LOAD ALL the memory may be unusable.

### Erasing the memory

1. Hold **ERASE + PAGE UP + PAGE DOWN** while switching on.
2. The display asks `PRESS RECORD TO ERASE EVERYTHING`.
3. **RECORD** erases all parts and songs. **STOP** cancels.

The SLOP-8 settings (mutes, quick parts, remote control, sync pulses, swing, strength, quantize while recording) are not erased.

> **Original:** it erases at once, without asking. Hold the three keys for 3 seconds. After erasing, switch off and on once before you load a backup or record: otherwise it can happen that the MMT-8 erases itself again.

> **Original:** **never hold LOOP + QUANTIZE while switching on.** That starts the factory test, which erases all songs.

### Switching off

It is safe while the MMT-8 is stopped or playing. While recording, the take is lost. With the memory almost full, wait a few seconds after STOP, after choosing a part and after QUANTIZE. Never switch off while a backup is coming in.

## 12. If something goes wrong

| What you see | Likely reason |
|---|---|
| No sound | The track is muted, or the MIDI channel does not match your sound module |
| Nothing was recorded | The RECORD light was off: see [Choosing the track](#choosing-the-track) |
| The new take is on another track | You only tapped RECORD, so the MMT-8 took the next empty track |
| Old notes are gone after recording or dropping in | The first round erases them, also when you play nothing. To keep them, record on another track, then MERGE |
| The part does not loop while recording | LOOP is off, or the part has no length |
| A track went silent | A track key was pressed without RECORD, or before it. Press it again |
| Track keys flash and act late | LIVE MUTES is not at AT ONCE |
| Mutes come back by themselves | SAVED MUTES is at FROM PART, or a song sets them. Choose IGNORED |
| STOP starts playing | It had already stopped. STOP while stopped means "continue" |
| PLAY stops at once | An empty song is chosen, for example song 99 after loading a backup. Or CLOCK SOURCE is TAPE SYNC IN |
| All notes of the part are gone | ERASE + RECORD erases the whole part. Hold COPY, press ERASE to get it back |
| RECORD does nothing while playing | The part has changed since PLAY. Press STOP, then PLAY |
| Aftertouch or SysEx is not recorded | Switch it on in MIDI FILTER |
| Notes on channel 16 are not recorded | It is the remote control channel |
| Only one channel is recorded | MIDI FILTER, RECORD ON MIDI CHANNEL is not at ALL |
| Every note sounds twice | MIDI ECHO is on and your keyboard plays its own sounds too |
| QUANTIZE uses another grid | + and – in step entry change it too |
| Notes are not quantized all the way | STRENGTH is not at 100 % |
| Quantized notes sound uneven | SWING is not at 50 % |
| Drums play wrong sounds after TRANSPOSE | They were transposed too. Undo, and leave the drum track out |
| A backup does not arrive | Send it again |

For anything stranger, **press nothing else**, and write down the display, the lights, the tempo and the part length.

**Known limits**

- While recording, old notes on beat 1 sound a little late right after the loop point: about 8 ms with a few dozen notes, more with many: up to 27 ms in the third round with 240 notes a round (emulator). Playback is on time.
- When MIDI comes in while the MMT-8 plays, it can now and then send a damaged message, for example a wrong note. The original does this too. While playing, 3.12 and the original do it equally often. While loop recording, 3.12 may do it slightly more often: 13 of 40,690 messages against 2 of 20,598 in our test with heavy MIDI input.
- After a change of the record track, notes on other tracks can be late once: about 14 ms with 72 notes in the part.
- A very short note exactly on beat 1 of a very full track can be stored even shorter while recording in a loop.
- A note played right before STOP can be lost in a part without a length. The original does this too.
- Copying from a new part that has no length yet makes that part lose its name and MIDI channels. Give it a length first.
- A damaged backup file is loaded without a check. The original does this too.
- Tape sync pulses can come up to 35 ms late at the loop point while recording. The original does this too.
- Overdubbing extremely dense MIDI can lose notes at the loop point. In the emulator nothing was lost up to 10 % of what a MIDI cable can carry at 20 BPM, 30 % at 120 BPM and 50 % at 255 BPM.

## 13. Changing from the original, and back

- Parts, songs and backups work in both. Mutes stored in parts and the `BUFFER` part 99 travel along: the original ignores the mutes, and shows part 99 as a normal part.
- The original has no loop recording. Make takes one after another on different tracks, then use MERGE.
- Save a backup before you change the firmware.

### Installing SLOP-8

You need an EPROM programmer and a **27C256** EPROM (28 pins, 32K). An EPROM emulator that can act as a 27256 works too.

1. **Save all songs** over MIDI (from tape only, see [Songs on tape](#songs-on-tape)), and check that the dump is complete. The memory may not survive the change.
2. **Make the firmware file.** You need a copy of the original ROM, version 1.11 (32,768 bytes, checksum 91C7), for example read from your own chip. The patch only works on that version. The easiest way is the web page https://ewanuno.github.io/SLOP-8/: choose your ROM file and save the result. Your ROM is not uploaded. Or, in the folder with the downloaded files: `python3 apply_patch.py ORIGINAL.bin SLOP-8_3.12.bps SLOP-8_3.12.bin`. Any other program for BPS patches works too.
3. Write `SLOP-8_3.12.bin` to the EPROM and verify it. Your programmer should show checksum **9594**.
4. Unplug the MMT-8 and open it. Protect the chips from static electricity.
5. Note which way round the original EPROM sits, take it out carefully and **keep it**. If it is soldered in rather than in a socket, leave this to someone with experience.
6. Put the new one in the same way round and check that no pin is bent.
7. Switch on. If you used an EPROM emulator, erase the memory once and load your songs again: the swap can leave damaged data.
8. Check that the screen shows **SLOP-8 3.12**.

To go back, put the original chip in again. Songs made with this firmware also play on the original: load them from a dump.

### Which version has what

| | Original 1.11 | SLOP-8 2.21 | SLOP-8 3.12 |
|---|---|---|---|
| Loop recording, drop in and out, change the record track | No | Yes | Yes |
| Erase while recording | No | Yes | Yes |
| Live mutes, saved mutes, quick parts, remote control | No | Yes | Yes |
| Question before erasing the memory | No | Yes | Yes |
| Undo, quantize while recording, sync pulses | No | No | Yes |
| Swing, strength, backwards, rotate, transpose while playing | No | No | Yes |
| Step entry | No | No | Yes |
| Recording clears a stored mute | – | No | Yes |
| Songs on tape | Yes | Yes | No |

**In 2.21** the two mute pages have other names:

| 2.21 | Now |
|---|---|
| `MUTE ON NEXT BAR`: OFF, 01 to 16, END | `LIVE MUTES`: AT ONCE, EVERY 01 to 16 BEATS, AT END OF PART |
| `ON PART CHANGE`: ORIG, KEEP, PART | `SAVED MUTES`: FROM SONG, IGNORED, FROM PART |

### If you use the original: faults to avoid

All of these are fixed in SLOP-8 3.12.

| Fault in 1.11 | How to avoid it |
|---|---|
| All songs lost at the next power-on after recording very dense controllers (more than about 150 a second) | Move wheels and pedals less while recording, or switch controllers off in MIDI FILTER |
| STOP hangs when a lot of MIDI is waiting to go out | Thin out controllers. If it hangs, switch off and on |
| Pressing SONG or PART while MIDI comes in can hang or damage the songs (very rare) | Stop the other device first |
| A backup is lost right after loading if a MIDI clock is running (rare) | Stop the clock first |
| Memory damaged: insert or erase in EDIT, then PLAY and RECORD | Choose another track before you record |
| Memory damaged: change to an empty part while playing, then RECORD + PLAY with << or >> held | Press STOP first |
| Songs damaged: notes inserted in a part that has no length yet | Set the length first |
| COPY of a part to itself with one kind of data, such as ONLY NOTES, can fill the memory | Copy it to an empty part instead |
| Erasing in empty parts uses memory each time, dangerous when it is almost full | Do not erase empty parts |
| A first note between MIDI continue and the clock is lost, and QUANTIZE can hang on it | Start with MIDI start |
| All songs lost: another menu key pressed while EDIT still shows a message, then more edits | Leave EDIT with EDIT before you use another menu |
| Two SysEx messages directly after each other are recorded as one | Leave a short pause between them |
| MERGE and LENGTH can drop the rest of a track behind a SysEx message | Keep SysEx on a track of its own, and copy it before you change it |
| SysEx on a track with its own MIDI channel is sent with wrong data | Set the track to UNCHANGED |
| MIDI CHAN: one digit, then + or –, can set an impossible channel | Type two digits |
| MIDI input goes dead after too much data at once | Press PLAY, then STOP |
| Clock and click late at the loop point after recording, up to about 0.15 seconds | Do not record while other devices follow the clock |

**In SLOP-8 3.07** the functions are the same as in 3.12, but it sends damaged MIDI messages (a wrong note, channel or velocity) several times as often as the original while MIDI comes in, and its clock is up to 8 ms uneven while you press keys (original 3 ms).

**In SLOP-8 2.21** the faults with SONG / PART, with notes in a part without a length, with menu keys during an EDIT message, and those with two SysEx messages, MERGE and LENGTH are still there. It also has some of its own: copying a **track** while MIDI comes in can set the MIDI filter to one channel (set it back in MIDI FILTER, or switch off and on), and with a nearly full MIDI cable or a very fast external clock, some notes can be lost.

### What has been tested

**On one real MMT-8**, with versions leading up to 3.12 or test versions of them. 3.12 itself: loop recording, dropping in and out, changing the record track, dense control changes, external clock, mutes, program changes, SysEx and 60 dumps over MIDI all passed.

| Test | Result |
|---|---|
| Loop recording, 48, 142 and 189 notes | All notes kept, clock steady at the loop point |
| Dropping in and out, changing the record track | Correct |
| Dense control changes while loop recording, and STOP with 8 dense tracks playing | Songs intact, every STOP answered |
| Following an external clock, 80 to 240 BPM | Correct |
| Live mutes, stored mutes, program changes | Correct |
| SysEx on tracks with their own MIDI channel | Correct |
| 60 dumps in a row with a dense clock behind them | No songs lost |
| Swing, strength, backwards, rotate, transpose while playing, undo and redo | 35 cases, all as in the emulator |
| Step entry with undo and redo | 42 cases, songs correct in all. By hand with 3.07 too |
| Quantize while recording, 4 grids and tempos | Every note on the nearest line |

**Only in an emulator:** the sync pulses at the tape output, backups exchanged with the original 1.08, 1.09 and 1.11 in both directions, switching off at a bad moment, an almost full memory beyond a few cases, and several thousand random sessions with keys and MIDI.

**Not tested:** the sync output with other gear, and long use on stage.

The statements in this manual about both firmwares were checked in the emulator, on the original 1.11 and on SLOP-8.

*SLOP-8 is not made or supported by Alesis. This manual was written from scratch. The Alesis manual was used as a reference.*
