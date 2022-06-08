# What is timecode?

Timecode is simple it can be time of day in or even just time of running for dropout checking even this allows easy post sync, exact frame editing or exact record time information on a frame by frame basis.

Hours:Minutes:Seconds:Frames

HH:MM:SS:FF

01:03:03:00

Commonly it will be referred to as just "**TC**"

## [SMTPE **L**inear **T**ime**c**ode](https://en.wikipedia.org/wiki/Linear_timecode)

This form of timecode is common in modern use in prosumer-broadcast, as it is embedded into a single audio channel.

libltc tools can handle the generation and decoding of said timecode.

https://x42.github.io/libltc/
https://github.com/x42/ltc-tools
https://github.com/x42/libltc

## VITC - Vertical Interval Time Code

What is **V**ertical **I**nterval **T**ime**C**ode (VITC)

https://en.wikipedia.org/wiki/Vertical_interval_timecode

![](assets/images/VITS/VITC-ColorBars.png)

At the top of the visible image there are dots and dashes these represent bits of data that can embed timecode data for the absolute position of media on a tape.

Note: Blackmagic/AJA/Magewell A/D units (ADV-7850) have VITC processing check your reference captures if using industry-standard equipment over SDI you will most likely have SMPTE TC however Blackmagic stock drivers won't capture that timecode stream just use the first frame timecode.

## How do I create VITC?

There is currently [Unai.VITC](https://github.com/unai-d/Unai.VITC)

## Video8 & Hi8 / Digital8 & MiniDV

Video8 & Hi8 use Sony's RCTC (Rewritable Consumer Timecode) while there is not currently support for this with decode/tools however that data is embeede inside the RF and can be recovered.

(timecode should be currently extractable with firewire transfers on a digital8 camcorder? - needs checking)

Digital8 & DV/DVCam firewire transfers will give you ATC or Absolute Time Code called in metadata "Subcode Time Code" which is easily transferable to normal SMTPE or Quicktime TC via transcoding/remuxing if Final Cut Pro is used this will be done automatically, if not the data is still embedded into the .DV or .AVI file.

**Note!** HDV has SMPTE timecode with full 24-hour support as all HDV cameras had full TC generators as this was only prosumer/broadcast market.

## SMPTE VITC and Analouge Tapes

Formats like S-VHS, Betacam, 1" Type C all use VITC when recorded on a higher-end device or in production environments it will normally have SMPTE VITC in every single frame it looks like this notice the lines at the top above the video frame:

![](assets/images/VITS/CSI-VITC-Example.png)

This is what normal 720x608 SD archive feeds will look like where just the top VBI data is exposed.

## To export your TBC to VITC readable media:

`ld-chroma-decoder --ffll 2 --lfll 308 --ffrl 2 --lfrl 620 input.tbc`

## To extract & export VITC Timecode to a text file:

`ffmpeg.exe -i datainput.mkv -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -`

Simply replace **datainput.mkv** and **vitc.txt** names acordingly to your input and desired output name.

Example frame of VITC readout from FFMPEG:

     frame:0    pts:7920    pts_time:0.088
     timecode=00:00:06:10
     lavfi.readvitc.tc_str=01:03:02:24

# VITS - Teletext & Closed Captioning

## NTSC Closed Captioning

Closed Captioning EIA-608

There is CC or **C**losed **C**aptions in most TV broadcast recordings and some VHS releases

https://github.com/amiaopensource/sccyou

sccyou is a bash script that allows easy generation of standard .srt files

## PAL Teletext

Thanks to Ali1234 for the R&D into this.

VHS-Teltext Traslator

https://github.com/ali1234/vhs-teletext

Raspberry Pi based CC generator (Uses Composite, can be used on TRRS 3.5mm jack current pi's with breakout cables or older pi's with dedicated composite)

https://github.com/ali1234/raspi-teletext
