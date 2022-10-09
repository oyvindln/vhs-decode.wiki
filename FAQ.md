Frequently Asked Questions & Answers

## Q: Does xyz deck matter?

Its universal in terms of the hardware side VHS/SVHS/Beta/BetaCam/Umatic/Video8/High8 decks etc its practically all the same.

Wether its an NTSC/PAL/SECAM/MUSECAM deck this does not matter as long as the deck runs and picks up the signal.

For SVHS decks in NTSC land (USA/CA) It may be cheeper to import a PAL deck as the later 90's units support SECAM/NTSC (Thanks Linus...)

## Q: Can I capture Super VHS (SVHS) tapes on a normal standard VHS deck?

A: As your copying the signal before the hardware processing **YES**, as long as the deck tracks the signal you can decode it, however, most consumer/prosumer 90's decks have some form of SQPB mode to render a lower quality but viewable output.

On non SQPB or equivlent decks for conventional playback for video but HiFi/Linear audio will still work just fine but video will have massive colour/signal drop issues.

## Q: What is a TBC? Time Base Corrector

A: Analogue is like paper put though a shredder each frame is a bunch of lines of image information signal, each rotation of the head a new line gets written or read due to the mechanical nature and tolerance range these lines are almost never perfect an time base corrector looks at the signal and re-times the lines to be more even, to replace lost lines of information, but advanced time base correction can also correct more issues like colour signal errors & fully lost frames or fields of information.

VHS-Decode is the worlds first software TBC for tape media and its 100% free and 100% open-source developed.

For those who know what an TBC is, It beats the FA-310P and TBC-1000/3000. 

## Q: How do I get started what do I need?

A: Here's the full checklist

00. A Capture Solution [CXADC PCIe 1x add-in card](https://github.com/happycube/cxadc-linux3) or [DomesDayDuplicator USB 3.0](https://docs.google.com/document/d/1k2bPPwHPoG7xXpS1NCYEe3w_jD_ts0yRCp-2aQ6QoKY/edit?usp=sharing)
01. An basic modern desktop computer with an free PCIe 1x slot with Linux Mint or Ubuntu installed (can also use WSL2)
02. VCR & Tapes (also service manual if not visually easy to find test points)
03. A BNC connector with 50Ohm bable (Bulkhead / Pigtails style ready to solder or clamp to signal & ground points)
04. If conventional capture and or monitoring is needed during RF capture then adding an 10-100uf 16v capacitor on the test point before the RF cable is recommended this can be polymer or electrolytic standard or audio grade (10USD for an assortment box)
04. Storage at least 2-3GB for every min of expected capture time.
05. Optionally a CRT with underscan or H/V delay (Broadcast PVM or later Trinitrons etc) 
06. Basic Tools, and a modified flat head screwdriver tip for tape guide adjustment. (cut the middle leave 2mm on each side) 
07. 500GB to 2TB SSD storage for capture, compression & decoding with 8-18TB HDD for storage (dependent on amount & runtime of tapes 2TB NVME and 8TB HDD should cost around 180-220USD or so TBC files can be deleted keeping only the log files, commands used, video export, and FLAC compressed RF copy's)

## Q: Why does the colour sometimes look weird in ld-analyse?

It combines the signal to the same effect as SOX commands so consider it **experimental** but good enough for checking.

## Q: Is RF capture like normal video capture?

A: No it's a little more advanced & simple, instead of using the standard video outputs you are directly tapping into the Video/HiFi test points this provides the raw unprocessed signal off tapes, these test points are universal for recording and playback adjustment on all video tape decks regardless of the format/region of the medium.

Once you have made a capture setup and your workflow is in order it's as simple as connecting up your RF, capturing a signal, 1 command decode, use ld-analyse to check, 1 command export video, simple as copy-paste edit command per tape.

## Q: Is this the best way to preserve analogue media?

A: Yes, aside from building some new deck from the abasolute groud up its as good as it will ever possibly get. 

Capture today decode foever, the RF capture process involves capturing an exact copy of the **original modulated signal content** then using FLAC compression this data is then preserved in a generic format your digitising an unprocessed signal vs capturing an processed one i.e S-Video or Composite witch is always going to be limited to the processing ability's of both the VCR and the capture card used and video codec used to save that video file.

Due to this process there are fewer worries if there is tape shedding or handling damage happens afterwards if the data was fine on one run it can be combined later so keeping original media is always recommended.

Now you need one capture device per signal so while it's simple you may depending on the investment of setup i.e one CX card over 2, you will need to do multiple capture runs, for example, VHS has 2 modulated signals one for Video and one for HIFI audio if your tapes only have Linear then you will need to conventional capture the audio this is why refrance captures are recommended during your RF capture to save on tape re-runs.

Linear Audio capture? Well the Zoom F3 in 32-bit float 48khz or 192khz mode uncomprssed with high quality RCA to XLR cables is about as good as it gets.

This is less of an issue for one combined signal formats like Video8 & High8 which has a single point of RF capture with a signal signal containing all information Video/Audio/Timecode on different modulated carriers.

## Q: What are the costs compared to for example a 1000USD+ conventional setup?

A: It costs 60-300USD depending on your level of setup you wish to invest in CX Cards are 20-35USD per card and basic tools/cabling is under 50USD depending on how low you need to go but 2 fully assembled DdD units can cost around 300USD each or more with current DE0-Nano inflation/availability issues in 2022 ware as China has 1000's of CX cards available so if you already have a VCR/Desktop your just 2 steps away.

As always storage costs are relative to the amount of media so 325MB-500MB per minute of permanent capture space needs to be calculated but 60min or a 1 hour tape should after beaing sampled down to 16msps 8-bit with FLAC compression if needed fit on a standard BD-R 25GB M-Disk for example around 5USD cost (25USD per 5 pack) with 8TB drives costing only 90-130USD a unit for server grade drives BDXL burners are only 80USD if you have one for ripping blu-rays then 9/10 it supports M-Disk if it was made after 2013.

## Q: Does VHS-Decode produce a better picture than an Panasonic AG-1980P/NV-HS950B with its TBC/DNR for example?

A: It does everything broadcast and consumer TBCs like the FA-310P and TBC-3000 can do and more down to frame or even RF sample-level control as its non-real-time after-the-fact processing every single frame could be decoded differently if absolutely needed the best example of this is the `--recheck_phase` & `-ct` commands witch correct video colour phase errors and lower noise or the blotchy colour effect providing an very clean image.

NV-HS950B with TBC on (S-Video to Blackmagic Analogue to SDI *ADV7842 Based Unit*) (720x576)

![Conventional](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-ADV-BlackMagic-NV-HS-950B-PAL.jpg)

NV-HS950B ENV Test Point RF tap (VHS-Decode with -ct --recheck_phase) (928x576)

![VHS-Decode](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-DdD-Decode-NV-HS-950B-PAL.jpg)

As it's not baked-in like a video file you're not stuck with a fixed quality level or fixed processing just the potential of the media format itself.

You can re-decode until perfectly adjusted and encode the decoded output to adjusted video files without even touching an video editor if you so wished.

## Q: Do I need a normal capture card or a conventional setup at all?

A: Essentially you don't even need a monitor for your VCR, with just a CX card you can see a full-frame live output of the composite signal although it will be unstable, but practically if you can get your hands on a Sony PVM (or JVC's) it will make your life easier to check for VBI data, and servcing of your VCR/VRT but any basic TV/CRT would allow you to visually adjust the tracking as well using playback then slow advance or pause + fast forward etc.

## Q: I have hard white lines in my decodes what are these?

This could be several things:

01. **Loss of Tracking**

Solution: Visually adjust tracking and re-capture.

02. **Weak RF Signal Output**

Solution: Try increasing the gain or add a 10-100uf 16v electrolytic or polymer capacitor to the RF tap point before cabling negative on test point positive on cable.

03. **Hard Dropouts** (large white lines across the whole frame)

Solution: Tapes can have a magnetic loss, shedding or clogged heads if the latter then cleaning is all you can do alongside stitching captures and or stacking them after the fact.

04. White lines at the exact position every few seconds on a known good tape?

Solution: VCR solder joints can weaken over time check your head-amp/head-drum and put some flux on the solder joints and reflow them for 2-3 seconds with a conical tip on a soldering iron at 340°C then clean with rubbing alcohol.

## Q: I have issues with RF captures with a monitor connected?

A: It's pulling too much signal, either add a capacitor 10uf to 100uf 16v in-line with your RF tap point is common practice or just disconnect all but the RF capture hardware.

## Q: What about VITC Timecode and Subtitles/Teletext data?

A: If the signal portion is intact and or correctly recorded, VBI area data is 100% recoverable as decoding outputs the full 1135x625 PAL & 910x525 NTSC frame to work with any standard tools or FFMPEG can handle it (however ld-process-vbi will cover all of this in future updates) [wiki information on this.](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles)

## Q: Why does decode only run at 2-3fps on X86 hardware and 5-7fps on an M1 / M1 Max?

A: CPU & Cache speed are the main bias in terms of computing to processing speed this means today the more highly integrated systems like Apple's M1 silicone will currently be the most effective hardware, but it's worth keeping in mind the software is nowhere near-complete nor extremely optimised, but at current state the decoder with 10-15 years newer hardware will be able to do real time if not faster.

However, this does not stop you from running multiple decodes and separate points on the RF capture and then stitching the video export after the fact on high core systems for the small extra post-handling trade-off if you have an 16 or 64 core threadripper for example this is useful each decode will only use 6-8 threads at most currently.

## Q: Why is my expensive JVC Prosumer Deck so low signal?

A: This is an interesting thing that needs more per model documentation JVC decks generally seem to have weaker raw RF output compared to Panasonic/Samsung decks on there test points meaning they may be fancy for covenantal but in reality they are terrible for archival and proper digitisation as they are quite inflated as well. 

## Q: Ware is vhs-decode.exe / ld-decode.exe / cvbs-decode.exe ??

A: Currently there is no Windows or MacOS executable versions but there will be soon for now for most users Virtual Machines, and WSL2 is good enough with USB bootable Linux installs also being viable for CXADC use.

## Q: Can the TBC files be played back to Composite/S-Video?

A: Yes using the FL2K VGA adapters and breakout cables we have achived this [TBC-Analouge](https://github.com/oyvindln/vhs-decode/wiki/TBC-To-Analouge)
