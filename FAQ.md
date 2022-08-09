Frequently Asked Questions & Answers

## Q: How do I get started what do I need?

A: Here's the full checklist

00. A Capture Solution [CXADC](https://github.com/happycube/cxadc-linux3) or [DomesDayDuplicator](https://docs.google.com/document/d/1k2bPPwHPoG7xXpS1NCYEe3w_jD_ts0yRCp-2aQ6QoKY/edit?usp=sharing)
01. An basic modern desktop computer with an free PCIe 1x slot with Linux Mint or Ubuntu installed.
02. VCR & Tapes (And it's service manual if not visually easy to find test points)
03. BNC with 50Ohm Cable (Bulkhead, Pigtails to solder or clamp to signal & ground points)
04. Storage at least 1-2GB for every min of expected capture time.
05. Optionally a CRT with underscan or H/V delay (Broadcast PVM or later Trinitrons etc)
06. Basic Tools, and a modified flat head screwdriver tip for tape guide adjustment.
07. 500GB to 2TB SSD storage for capture and compression & decoding with 4-18TB HDD for storage (dependent on the scope of the runtime of tapes and amount of tapes)

## Q: Why does the colour sometimes look weird in ld-analyse?

It's a work in progress as currently, it combines the signal to the same effect as SOX commands so consider it **experimental** but good enough for the checking tool it is.

## Q: Is this the best way to preserve analogue media?

A: While keeping original media is always recommended, the RF capture process involves capturing an exact copy of the **original modulated signal content** so keeping the FLAC compressed RF capture is the best possible current method.

Now you need one capture device per signal so while it's simple you may depending on the investment of setup i.e one card over 2, you will need to do multiple capture runs, for example, VHS with HIFI audio is 2 one for video and one for audio as these have to be done separately

This is less of an issue for one combined modulated signal format like Video8/HI8 which has a single point of capture containing all information Video/Audio/Timecode.

## Q: What are the costs compared to for example a 300-10k conventional setup?

A: It costs under 60-600USD depending on your level of setup you wish to invest in CX Cards are 20-35USD per card and basic tools/cabling is under 50USD depending on how low you need to go but 2 fully assembled DdD units can cost around 300USD each or more with current DE0-Nano inflation/availability issues in 2022.

As always storage costs are relative to the amount of media so 0.5-1GB per minute of permanent capture space needs to be calculated but 90min tapes FLAC compressed should fit on a 100GB M-Disk for example.

## Q: Is RF capture like normal video capture?

A: No it's a little more advanced & simple, as your copying the whole signal stored on tape as it's being played back before its being processed by the VCR's internal hardware there are fewer worries if there is tape shedding or handling damage if the data was fine on one run this is stitchable in post-editing.

Once you have made a capture setup and your workflow is in order it's as simple as connecting to a signal, capturing a signal, 1 command decode, use ld-analyse to check, 1 command export video, simple as copy-paste edit command per tape.

## Q: Does VHS-Decode produce a better picture than an AG-1980P/FS-200 with TBC on for example?

A: It does everything broadcast TBCs can do and more down to frame or even RF sample-level control as its non-real-time after-the-fact processing every single frame could be decoded differently if absolutely needed the best example of this is the `--recheck_phase` command witch on each frame makes sure the colour is correctly processed in simple terms with a small hit to processing speed.

NV-HS950B with TBC on (Blackmagic Analogue to SDI *ADV7842 Based Unit*)

![Conventional](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-ADV-BlackMagic-NV-HS-950B-PAL.jpg)

NV-HS950B Test Point RF tap (VHS-Decode with -ct --recheck_phase)

![VHS-Decode](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-DdD-Decode-NV-HS-950B-PAL.jpg)

As it's not just a baked as is a video file you're not stuck with a fixed quality level or fixed processing just the potential of the media format itself and magnetic condition you can re-decode until perfectly adjusted.

## Q: Do I need a normal capture card or a conventional setup at all?

A: Essentially you dont even need a monitor for your VCR, with just a CX card you can see a full-frame live output of the composite signal although it will be unstable, practically if you can get your hands on a Sony PVM (or JVC's) it will make your life easier to check for VBI data and alignment and tape stability and servicing ease.

## Q: I have hard white lines in my decodes what are these?

This could be several things:

01. **Loss of Tracking**

Solution: Visually adjust tracking and re-capture.

02. **Weak RF Signal Output**

Solution: Try increasing the gain or add a 10-100uf 16v electrolytic or polymer capacitor to the RF tap point.

03. **Hard Dropouts** (large white lines across the whole frame)

Solution: Tapes can have a magnetic loss, shedding or clogged heads if the latter then cleaning is all you can do alongside stitching captures and or stacking them after the fact.

## Q: I have issues with RF captures with a monitor connected?

A: It's pulling too much signal, either add a capacitor 10uf to 100uf 16v in-line with your RF tap point is common practice or just disconnect all but the RF capture hardware.

## Q: What about VITC Timecode and Subtitles/Teletext data?

A: If the signal portion is intact and or correctly recorded, VBI area data is  100% recoverable as decoding outputs the full 1135x625 PAL & 910x525 NTSC frame to work with any standard tools or FFMPEG can handle it (however ld-process-vbi will cover all of this in future updates) [wiki information on this.](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles)

## Q: Why does decode only run at 2-3fps on X86 hardware and 5-7fps on an M1 / M1 Max?

A: CPU & Cache speed are the main bias in terms of computing to processing speed this means today the more highly integrated systems like Apple's M1 silicone will currently be the most effective hardware, but it's worth keeping in mind the software is nowhere near-complete nor extremely optimised.

However, this does not stop you from running multiple decodes and separate points on the RF capture and then stitching the video export after the fact on high core systems for the small extra post-handling trade-off.

## Q: Why is my expensive JVC Prosumer Deck so low SNR?

A: This is an interesting thing that needs more per model documentation JVC decks generally seem to have weaker raw RF output compared to Panasonic/Samsung decks.


## Q: Can I capture Super VHS (SVHS) tapes on a normal standard VHS deck?

A: As your copying the signal before demodulation **YES**, as long as the deck tracks the signal you can decode it, however, you won't get a clean conventional playback for video but HiFi/Linear audio will still work just fine.
