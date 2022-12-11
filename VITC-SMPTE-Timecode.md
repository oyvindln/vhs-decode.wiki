# What is SMPTE **V**ertical **I**nterval **T**ime**C**ode?

SMPTE just stands for Society of Motion Picture and Television Engineers, the body that created the standard.

VITC timecode is a method of visually embedding time information into an video signal, using 2 rows of white lines.

It will be time of day or running time typically in ''free running'' mode in consumer usage.

There is 2 versions non-drop frame and drop frame this can tell you if there is image loss or not.

in or even just time of running for dropout checking even this allows easy post sync, exact frame editing or exact record time information on a frame by frame basis.

Timecode looks like this:

01:03:03:12

Hours:Minutes:Seconds:Frames

1 Hours : 3 Minutes : 3 Seconds : 12 Frames

Commonly it will be referred to as just "**TC**"

What is **V**ertical **I**nterval **T**ime**C**ode (VITC)

An example frame of FFMEPG VITC readout from an SVHS-C tape

    lavfi.readvitc.found=1
    lavfi.readvitc.tc_str=01:18:41:00
    frame:629  pts:25160   pts_time:25.16

### Note!

To use commands in Windows use ffmpeg.exe at the beginning of the command with FFMPEG inside the video files directory.

# Exporting VITC to file

Thanks to FFMPEG we have a useful filter to read this data in software, although it is technically human readable.

Simply edit the below commands and replace "input.tbc" / "input.mkv" and "output.mkv" / "vitc.txt" with your input files and desired output name.

# ld-chroma-decoder direct luma export:

## PAL Extract .TBC to Luma only

    ld-chroma-decoder --ffll 2 --lfll 308 --ffrl 2 --lfrl 620 input.tbc

## NTSC Extract .TBC to Luma only

   ld-chroma-decoder --ffll 2 --lfll 308 --ffrl 2 --lfrl 520 input.tbc

# Gen Chroma Script Export Video with full top VBI Area.

## PAL:

    ./gen_chroma_vid.sh --ffll 2 --lfll 308 --ffrl 2 --lfrl 620 <capture>

## NTSC:

    ./gen_chroma_vid.sh --ffll 2 --lfll 308 --ffrl 2 --lfrl 620 <capture>

## Extract VITC from video file with a VBI area.

    ffmpeg -i datainput.mkv -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -

# Extract VITC from .TBC (Luma) to .TXT

## PAL:

    ffmpeg -hide_banner -y -async 1 -f rawvideo -pix_fmt gray16 -video_size 1135x626 -i "input.tbc" -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -

## NTSC:

    ffmpeg -hide_banner -y -async 1 -f rawvideo -pix_fmt gray16 -video_size 910x526 -i "input.tbc" -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -

# FFMPEG Quick Export Luma B/W FFV1 .MKV

## PAL:

    ffmpeg -hide_banner -y -async 1 -f rawvideo -pix_fmt gray16 -video_size 1135x626 -i "input.tbc" -vf "il=l='i':c='i',bwdif" -c ffv1 -pix_fmt gray16le -aspect 939:626 -r 50 "output.mkv"

## NTSC:

    ffmpeg -hide_banner -y -async 1 -f rawvideo -pix_fmt gray16 -video_size 910x526 -i "input.tbc" -vf "il=l='i':c='i',bwdif" -c ffv1 -pix_fmt gray16le -aspect 760:526 -r 60000/1001 "output.mkv"

# How do I create VITC?

There is currently [Unai.VITC](https://github.com/unai-d/Unai.VITC)

And hardware generators are still available on sites like eBay witch can use VITC/LTC cross translation.

## [SMTPE **L**inear **T**ime**c**ode](https://en.wikipedia.org/wiki/Linear_timecode)

This form of timecode is common in modern use in prosumer-broadcast, as it is embedded into a single audio channel.

libltc tools can handle the generation and decoding of LTC timecode.

https://x42.github.io/libltc/

https://github.com/x42/ltc-tools

https://github.com/x42/libltc

## SMPTE VITC and Analogue Tapes

Formats like S-VHS, Betacam, 1" Type C all use VITC when recorded on a higher-end device or in production environments it will normally have SMPTE VITC in every single frame it looks like this notice the lines at the top above the video frame:

This is what normal 720x608 SD archive feeds will look like where just the top VBI data is exposed.

https://en.wikipedia.org/wiki/Vertical_interval_timecode

Modern usage of VITC will look very sharp form betacam tapes etc:

![](assets/images/VITS/CSI-VITC-Example.png)

Composite or SVHS based VITC will look slightly softer for example:

![](assets/images/VITS/VITC-ColorBars.png)

At the top of the visible image there are dots and dashes these represent bits of data that can embed timecode data for the absolute position of media on a tape.

## Conventional VITC Capture

Today AJA, Blackmagic & Magewell SDI and PCIe A/D units ([ADV-7850 Based](https://www.analog.com/media/en/technical-documentation/data-sheets/adv7850.pdf))
have VBI Data slicers this means they have Teletext/Closed Captions & VITC processing capability's if using industry-standard equipment for reference captures you will most likely have SMPTE TC mixed into your video stream.

**Note**: Blackmagic's stock capture application won't use the full as translated timecode stream just use the first frame timecode, external SDI recorders or using [V-Record](https://github.com/amiaopensource/vrecord).

## Video8 & Hi8 / Digital8 & MiniDV

Video8 & Hi8 use Sony's RCTC (Rewritable Consumer Timecode) while there is not currently support for this with decode/tools however that data is embedded inside the RF and can be recovered.

(Timecode should be currently extractable with firewire transfers on a digital8 camcorder/deck? - needs checking)

Digital8 & DV/DVCam firewire transfers will give you ATC or Absolute Time Code called in metadata "Subcode Time Code" which is easily transferable to normal SMTPE or QuickTime TC via transcoding/remuxing if Final Cut Pro is used this will be done automatically, if not the data is still embedded into the .DV or .AVI file.

**Note!** HDV has SMPTE timecode with full 24-hour support as all HDV cameras had full TC generators as this was only prosumer/broadcast market.
