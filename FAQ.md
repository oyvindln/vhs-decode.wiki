Frequently Asked Questions & Answers

## Q: Does xyz deck matter?

It's universal in terms of the hardware side VHS/SVHS/Beta/BetaCam/Umatic/Video8/High8/LaserDisc decks etc practically it's all the same and the capture methods used are hardware agnostic.

Whether it's an NTSC/PAL/SECAM/MUSECAM deck this does not matter as long as the deck runs and picks up the signal.

For SVHS decks in NTSC land (USA/CA) It may be cheaper to import a PAL deck as the later 90's units support SECAM/NTSC (Thanks Linus...)

## Q: Is RF capture like normal video capture?

A: No it's a little more advanced & simple, instead of using the standard video outputs such as Composite or S-Video (Though CVBS-Decode exists!) you are directly tapping into the Video/HiFi RF test points which provides the raw unprocessed FM modulated signal off tapes, these test points are universal for recording & playback adjustment on all video tape decks regardless of the format/region of the medium.

### [The Tap List (Examples of VCRs with RF taps)](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List)

Capturing the signal is just one click or command and decoding is just one command, converting the lossless .TBC to normal video is just 1 command, very simple operation copy, paste, edit and run.

You should always save your FLAC compressed RF captures that's the 1:1 copy of your tape!

## Q: Is decode good for LP & EP tapes?

While SP will always have a better signal, decode supports LP & EP just as well as SP in VHS & SVHS.

## Q: Can I capture Super VHS (SVHS) tapes on a normal standard VHS deck?

A: As your tapping into and capturing the signal before any hardware processing **YES**, as long as the deck tracks the signal you can decode it, however, most consumer/prosumer 90's to 2000s decks have some form of SQPB mode to output a lower quality but viewable output.

On non-SQPB decks, HiFi/Linear audio will work just fine but the video will have massive colour/signal drop issues on the normal video output.

## Q: What is a TBC? (Time Base Corrector) & What level of TBC can decode provide?

A: Analogue video is like paper put through a shredder each frame is a bunch of lines of analogue image information, each rotation of the head a new line gets written or read due to the mechanical nature and tolerance range these lines are almost never perfectly in sync on tape so a time base corrector looks at the signal and re-times the lines to be more even to each other.

VHS-Decode features the world's first software-defined digital TBC for analogue video media and its **100% free** and **100% open-source developed**

Digital time base correctors typically feature manual but mostly hands-off automatic video level, black level, chroma level & chroma phase adjustment alongside dropout compensation based on reference RF input, and frame storing for stable output for TV broadcast i.e 25i or 29.97i.

Automatic signal correction and drop-out detection is built into the decoding process, the TBC applies to the entire signal a full-frame tbc in simple terms outputting decoded information to a .TBC file.

The .TBC format supports stacking, dropout correction and fixed framerate output after initial decoding and correction processing which is mostly automatic unless manual overrides are used.

For those who know what an TBC or spent too much on one, It beats the FA-310P and TBC-1000/3000, DMR-ES10/15 handling LP and unstable media incredibly well.

## Q: How do I get started what do I need?

A: Here's the full checklist

00. A Capture Solution [CXADC PCIe 1x add-in card](https://github.com/happycube/cxadc-linux3) or [DomesDayDuplicator USB 3.0](https://docs.google.com/document/d/1k2bPPwHPoG7xXpS1NCYEe3w_jD_ts0yRCp-2aQ6QoKY/edit?usp=sharing)
01. An basic modern desktop computer with a free PCIe 1x slot with Linux Mint or Ubuntu installed (can also use WSL2)
02. VCR & Tapes (also service manual if not visually easy to find test points)
03. A BNC connector with 50Ohm RG316 cable (Bulkhead / Pigtails style ready to solder or clamp to signal & ground points)
04. If conventional capture and or monitoring is needed during RF capture then adding an 10-100uf 16v capacitor on the test point before the RF cable is recommended this can be a polymer or electrolytic standard or audio grade (10USD for an assortment box)
04. Storage at least 2-3GB for every min of expected capture time.
05. Optionally a CRT with under-scan or H/V delay (Broadcast PVM or later Trinitrons etc)
06. Basic Tools, and a modified flat head screwdriver tip for tape guide adjustment. (cut the middle leave 2mm on each side)
07. 500GB to 2TB SSD storage for capture, compression & decoding ideally an 8-18TB HDD for storage (dependent on amount & runtime of tapes 2TB NVME and 8TB HDD should cost around 180-220USD or so TBC files can be deleted keeping only the log files, commands used, video export, and FLAC compressed RF copy's)

## Q: Why does the colour sometimes look weird in ld-analyse?

It combines the signal to the same effect as SOX commands so consider it **experimental** but good enough for checking.

## Q: Is this the best way to preserve analogue media?

A: Yes, aside from building some new deck from the absolute ground up its as good as it will ever possibly get.

Capture today decode forever! The RF capture process involves capturing an exact copy of the **original modulated signal content** and then using FLAC compression this data is then preserved in a generic format you are digitising an unprocessed signal vs capturing a processed one i.e S-Video or Composite & possibly HiFi audio which is always going to be limited to the processing abilities of both the VCR and the capture hardware used and video codec used to save that video file and so on.

Due to this process, there are fewer worries if there is tape shedding or handling damage happens afterwards if the data was fine on the first run it can be combined later so keeping original media is always recommended.

## Q: Do I need a normal capture card or a conventional setup at all?

A: Essentially you don't even need a monitor for your VCR, with just a CX card you can see a full-frame live output of the composite signal although it will be unstable.

You will for linear audio capture still need a capture solution.

But in practical terms, if you can get your hands on a CRT, especially something like a Sony PVM or JVC equivalent it will make your life easier to check for VBI area data, and servicing of your VCR/VRT but any basic TV/CRT would allow you to visually adjust the tracking as well using playback then slow advance or pause + fast forward etc.

## Q: What about HiFi & Linear audio capture?

HiFi audio capture is just as easy as video, it's just another test point, however, some decks are better then others in terms of signal separation, so conventional capture alongside to capture audio is always recommended.

Now you need one capture device per signal so while it's simple you may depending on the investment of setup i.e one CX card over 2, you will need to do multiple capture runs.

For example:

VHS has 2 modulated signals one for Video and one for HiFi audio if your tapes only have Linear then you will need to conventionally capture the audio this is why reference captures are recommended during your RF capture to save on tape re-runs.

Linear Audio capture, either you can use line inputs or desktop interfaces but if you care about noise and post flexibility this tops out practically speaking at the Zoom F3 in 32-bit float 48khz or 192khz mode (48-92khz supported via USB interface mode) uncompressed with high-quality RCA to XLR cables is about as good as it gets, making sure to keep the linear heads clean.

This is less of an issue for one combined signal format like Video8 & High8 which has a single point of RF capture with a signal containing all information Video/Audio/Timecode on different modulated carriers.

## Q: What are the costs?

A: It costs 60-300USD* depending on your level of setup you wish to invest in and what hardware you already have available, The [white PCIe 1x CX Cards](https://www.aliexpress.com/item/1005003461248897.html) are 20-35USD per card and basic tools/cabling is under 50USD depending on how budget restrictive you need to be or if you preferer to make cables from the ground up etc.

Fully assembled DomesDayDuplicator (DdD) units can cost around 300USD each ware as China has 1000's of CX cards available so if you already have a VCR/Desktop you are just 2 steps away.

## Q: Does VHS-Decode produce a better picture than something like a Panasonic AG-1980P/NV-HS950B with its TBC/DNR for example?

A: It does everything broadcast and consumer TBCs like the FA-310P and TBC-3000 can do and more down to frame or even RF sample-level control as its entirely processed after the fact every single frame could be decoded differently if absolutely needed the best example of this is the `--recheck_phase` & `--ct` commands witch correct video colour phase errors and lower noise or the blotchy colour effect providing an very clean image.

NV-HS950B with TBC on (S-Video to Blackmagic Analogue to SDI *ADV7842 Based Unit*) (720x576)

![Conventional](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-ADV-BlackMagic-NV-HS-950B-PAL.jpg)

NV-HS950B ENV Test Point RF tap (VHS-Decode with `--ct` `--recheck_phase`) (928x576)

![VHS-Decode](https://github.com/oyvindln/vhs-decode/wiki/assets/images/example-media/Wedding-1999/Wedding-VHS-DdD-Decode-NV-HS-950B-PAL.jpg)

As it's not baked-in like a video file you're not stuck with a fixed quality level or fixed processing just the potential of the media format itself.

You can re-decode until perfectly adjusted and encode the decoded output to adjusted video files without even touching a video editor if you so wished.

## Q: I have hard white lines in my decodes what are these?

This could be several things:

01. **Loss of Tracking**

Solution: Visually adjust tracking and re-capture.

02. **Weak RF Signal Output**

Solution: Try increasing the gain or add a 10-100uf 16v electrolytic or polymer capacitor to the RF test point before cabling, negative leg on test point positive on cable to your tap point.

03. **Hard Dropouts** (large white lines across the whole frame)

Solution: Tapes can have a magnetic loss, shedding or clogged heads if the latter then cleaning is all you can do alongside stitching captures and or stacking them after the fact.

04. White lines at the exact position every few seconds on a known good tape?

Solution: VCR solder joints can weaken over time check your head-amp/head-drum and put some flux on the solder joints and reflow them for 2-3 seconds with a conical tip on a soldering iron at 340°C then clean them with rubbing alcohol.

## Q: I have issues with RF captures with a monitor connected?

A: It's pulling too much signal, either add a capacitor 10uf to 100uf 16v in-line with your RF tap point is common practice or just disconnect all but the RF capture hardware.

## Q: What about VITC Timecode & Subtitles like Closed-Captions/Teletext?

A: If the signal portion is intact and correctly recorded, the data in the VBI scan area can be extracted as decoding outputs the full 1135x625 PAL & 910x525 NTSC composite signal frame to work with so ld-process-vbi can handle it after TBC generation or FFMPEG can handle it after your video .mkv file is created.

[There are wiki pages for this subject](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles)

## Q: Why does decode only run at 2-5fps on X86 hardware and 7-8fps on an M1 / M1 Max?

A: CPU & Cache speed are the main bias in terms of frame processing speed this means today the more highly integrated all-on-one-chip systems like Apple's M1 line and newer will currently be the most effective hardware.

However, this does not stop you from running multiple decodes at separate points on the RF capture, and then stitching the video files afterwards, if you have a Threadripper or Xeon server this may interest you.

## Q: Will VHS-Decode ever be real-time?

With Ryzen 7000 and DDR5 Ram, tape decoding now is around 5fps on x86, M2 Apple silicone requires testing.

The software is nowhere near-complete nor extremely optimised for multi-threading past 6-8 threads, but at the current development pace and state the decoder with 5-10 years newer hardware will be able to do real-time if not faster if GPU support is implemented than beyond faster then real-time is more then possible.

## Q: Why is my expensive JVC Prosumer Deck so low signal?

A: This is an interesting thing that needs more per-model documentation JVC decks generally seem to have weaker raw RF output compared to Panasonic/Samsung decks on their test points meaning they may be fancy for covenantal but in reality, they are terrible for archival and proper digitisation as they are quite inflated as well.

## Q: Ware is vhs-decode.exe / ld-decode.exe / cvbs-decode.exe ??

A: Currently there are no pre-compiled Windows or MacOS executable versions currently (Yes it is supported) but there will be soon for now for most users Virtual Machines, and WSL2 is good enough with USB bootable Linux installs also being viable for CXADC use on a standard windows desktop.

## Q: Can the lossless .TBC files be played back to Composite/S-Video?

A: Yes using an ADC (Analogue to digital converter)

Using the FL2K VGA adapters and breakout cables we have achieved this for more information read [TBC-Analouge](https://github.com/oyvindln/vhs-decode/wiki/TBC-To-Analouge)

You can also create TBC files with the [chroma-encoder](https://github.com/happycube/ld-decode/wiki/ld-chroma-encoder) from the ld-tools suite which will take raw RGB or YCbCr encoded data and make a single Composite or S-Video separated file.

## Q: What's the catch?

Welcome to the digital era.

The final and ongoing cost will be data storage, which is relative to the amount of media, so if you know how long your media runs for you can get a comprehensive cost calculation + 10-20% for overhead, with current standards expect around:

* RF 1.5-4.5GB per minute of real-time capture space.

* FLAC Compressed RF 325MB-600MB per minute of permanent space.

* .TBC PAL being 4.2GB/min (2.1GB each for chroma/luma data) (252GB/hour ish)

* .TBC NTSC being 3.4GB/min (1.7GB each for chroma/luma data) (204GB/hour ish)

* .mkv FFV1 video files are around 70-80mbps or just under 1GB per minute.

If you have a lot of tapes over 100+ hours worth, an 2TB M.2 NVME capture drive and an 8TB (WD/Seagate Sucked Drives are cheep) working space is recommended as this gives enough space to work on 2 full 90min tapes at the same time or capture and compress a single 6-hour tape and or decode it to the HDD.

Now saving the RF data is actually more practical than video considering the decoders and their dependencies are all under 1GB of data so you are better off archiving the compressed and possibly down-sampled RF to M-Discs or if your rich GlassMasterDiscs, they both use the BD (Blu-Ray) standard and have a real-world archive life of 100+ years in a 15-20c environment slightly less if 30-40c etc.

## 16msps 8-bit with FLAC compression for VHS/BetaMax:

* 45min tape - 15GB
* 60min tape - 19.44GB
* 75min tape - 24.30GB (25GB M-Disk/GlassMasterDisc)
* 90min tape - 29.16GB (S-VHS/VHS-C tape max)
* 120min tape - 38.88GB
* 150min tape - 48.6GB (50GB M-Disk) (50GB GlassMasterDisc Max)
* 3-hour tape -  58.32GB (VHS SP Max)
* 240min tape - 77.76GB
* 5-hour tape - 97.2GB (100GB M-Disk Max)
* 6-hour tape - 116.64GB (128GB Sony Quad Layer BDXL Max) (VHS LP Max)

A standard BD-R 25GB M-Disk for example costs around 5USD cost (25USD per 5 pack) 25-30USD for a 100GB single disc and 80-100USD for a 5 pack of 100GB discs.

8TB 3.5inch drives costing only 90-130USD a unit for server-grade drives. (SAS drives can be had even cheaper at the cost of SAS controllers)

BD/BDXL burners are only 45-80USD (all made after 2014 practically support M-Disk Blu-Ray)