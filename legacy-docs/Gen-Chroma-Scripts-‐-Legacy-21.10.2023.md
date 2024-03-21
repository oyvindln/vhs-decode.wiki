# Video Exporting & Gen Chroma Scripts


Back Page [RF Capture Decoding Guide](https://github.com/oyvindln/vhs-decode/wiki/RF-Capture-Decoding-Guide) 

Forward Page [Post-Processing Guide](https://github.com/oyvindln/vhs-decode/wiki/Post-Production)

## This is a guide on making video exports.

*And a basic post-processing handbook*

`./gen_chorma_vid.sh` - The script that takes your media and makes the video file.

This guide assumes you have a WSL2 or Windows Box handy, expanded guides for MacOS and Linux will follow later but this is the easiest from a hassle perspective currently.

This guide covers both NTSC & PAL formats. 


## Notes 


**Note!** Always keep your `.log` & `.json` files even if you delete your TBC files after you are happy with your export.

**Note!** The Chroma-Decoder can have issues with low memory (RAM) systems (less then 32GB) as it can consume upto 35GB and sometimes crash.

**Note!** Y/C TBCs (VHS, BetaMax) are 2 files and CVBS TBCs (LaserDisc, SMPTE 1" Type C) are 1 single file. 


## Y/C (S-Video) TBC files to video


This is currently done via the `gen_chorma_vid.sh` script.

(Internally pipes chroma data to `ld-chroma-decoder` combineds it and then encodes it with `FFmpeg`)

Converting your Y/C (S-Video) TBC files to usable colour video files is done via script.

Basic Use:

    ./gen_chroma_vid.sh INPUT (.tbc file name without .tbc)

Command Examples:

    ./gen_chroma_vid.sh -v -s <skip number of frames> -l <number of frames long> -i <.tbc filename without .tbc extension>

The `-a` option can embed an audio file, such as audio decoded via [HiFi Decode](https://github.com/VideoMem/ld-decode/tree/hifi-decode)

    ./gen_chroma_vid.sh -v -s <skip n frames> -l <n frames long> -a <capture>.flac -i <.tbc filename without .tbc extension>

So for example open terminal in the directory of target TBC/Metadata files and run

    ./gen_chroma_vid.sh -v -s <skip n frames> -l <number of frames long> -a <capture>.flac -i <.tbc filename without .tbc extension>


## CVBS (Composite) TBC files to video


This can be done via `ld-chroma-decoder` & then piped to `FFmpeg` directly

Replace `INPUT.tbc` & `OUTPUT.mkv` with your respective input file and desired output file name.

Basic FFV1 10-bit 4:2:2 Export:

NTSC:

    ld-chroma-decoder --decoder ntsc3d -p y4m -q INPUT.tbc| ffmpeg -i - -c:v ffv1 -level 3 -coder 1 -context 1 -g 1 -slicecrc 1 -vf setfield=tff -flags +ilme+ildct -color_primaries smpte170m -color_trc smpte170m -colorspace smpte170m -color_range tv -pix_fmt yuv422p10le -vf setdar=4/3,setfield=tff OUTPUT.mkv

PAL:

    ld-chroma-decoder --decoder transform3d -p y4m -q INPUT.tbc| ffmpeg -i - -c:v ffv1 -level 3 -coder 1 -context 1 -g 1 -slicecrc 1 -vf setfield=tff -flags +ilme+ildct -color_primaries bt470bg -color_trc gamma28 -colorspace bt470bg -color_range tv -pix_fmt yuv422p10le -vf setdar=4/3,setfield=tff OUTPUT.mkv

## Pre export TBC adjustments via ld-analyse 

TBC Viewer & Adjustment tool can adjust metadata alongside reading it, you can ignore this step however it is useful to learn to make better finer adjusted exports.

As [ld-analyse](https://github.com/oyvindln/vhs-decode/wiki/ld-analyse-User-Guide) reads the `.tbc` & `_chroma.tbc` files and combines them together in real-time with the ld-chroma-decoder this allows you to play with different chroma decoders and filtering settings on a basic level.

PAL Transform 2D for VHS & 3D for CVBS sources for example.


This is to the same effect as [SOX combining commands](https://github.com/oyvindln/vhs-decode/wiki/ld-analyse-User-Guide#y--c-combining-with-sox) on some media consider it good enough for checking but make a short video export with `./gen_chroma_vid.sh -l 300 input-tbc-name` script to see the real media result.

You can adjust these sliders and `save` an updated `.json` with these values that the `gen_chroma_vid.sh` script will read.

* Export PNG (Of Current Frame)

* Chroma Gain (Intensity)

* Chroma Phase (Hue Control)

* Luma Noise Reduction (PAL/NTSC)

* Chroma Noise Reduction (NTSC Only)

* Export Dropout Analysis (Open window & screenshot it currently)

* Export Black SNR Analysis (Open window & screenshot it currently)


<img src="https://user-images.githubusercontent.com/56382624/215228454-b8aa4518-b063-413c-be06-a79a0ad3903a.png"  width="500" height="">

<img src="https://user-images.githubusercontent.com/56382624/215228239-d6aa11fe-e001-494c-9246-a4a9f95c180e.png"  width="500" height="">

<img src="https://user-images.githubusercontent.com/56382624/215228230-b0eb053f-b709-422a-b7e7-ea092bd3cac4.png"  width="500" height="">


# NOTE!

You **need** to flag your aspect ratio correctly the export from the scripts will be correct but you need to keep this in mind for post processing.

## Standard Export (4:3 Standard)

    ./gen_chroma_vid.sh input-tbc-name

<img src="assets/images/Post-Processing/TV-PC-Levels.png" width="600" height="">

## Standard Export (16:9 Letterbox)

PAL:

    ./gen_chroma_vid.sh --ffll 2 --lfll 308 --ffrl 118 --lfrl 548 <tbc-name>

NTSC:

    ./gen_chroma_vid.sh --ffll 2 --lfll 308 --ffrl 118 --lfrl 453 <tbc-name>

These commands work well for 16:9 widescreen letterbox crop tapes rendering only the centre making a `928x432 PAL` & `760x432 NTSC` Image ideal for scaling/de-interlacing to 720p 50/60p for Blu-Ray mastering.

<img src="assets/images/Post-Processing/Munday-Walking-Around-Garden-Letter-Box-Crop.png" width="600" height="">


## Full Vertical Export (5:4 Active + VBI Area Export)

These set your output to give you a full vertical image with the VBI area `928x624 PAL` `760x528 NTSC`

This is not perfect due to the lack of horizontal adjustment from the chroma-decode currently.

PAL:

    ./gen_chroma_vid.sh --ffll 2 --lfll 308 --ffrl 2 --lfrl 620

NTSC:

    ./gen_chroma_vid.sh --ffll 1 --lfll 259 --ffrl 2 --lfrl 525

This produces an image like this allowing you to read VBI data, however, if your image is not centred properly this will make a hard right cut.


<img src="https://user-images.githubusercontent.com/56382624/215228297-b74d620a-b463-46f3-9deb-b6aa3a03024b.png" width="500" height="">

### In the future, it will be more like this:

<img src="assets/images/VITC/Ebay-NV-S7-VHS-SP-Full-Frame-Interlaced-25i-VITC-centered-crop.jpg" width="505" height="">

## Full Frame Output

`-f` or `--full`

Sets the output to full-frame of composite video signal 1135x625 PAL & 910x525 NTSC **Experimental**

[![Panasonic-NV7-Humid-Tropics-Biome-VITC-Full-Frame](assets/images/VITC/Eden_Project_Demo_Tape_VHS_SP_deinterlaced_Video_Levels.png)](https://odysee.com/@vhs-decode:7/vhs-decode-full-frame-pal-2022:9)

----


# Viewing Video Files On Computers


### We recommend [Media Player Classic](https://codecguide.com/download_k-lite_codec_pack_mega.htm) & [VLC](https://www.videolan.org/)

Due to video displays on TVs and PC monitors using different levels, you need to convert `16-235` to `0-255` this can be done via a simple shader filter in MPC for example.


<img src="assets/images/Post-Processing/Media-Player-Classic-Shader-Filters.png" width="500" height="">


With PC Levels

<img src="assets/images/Post-Processing/TV-With-PC-Levels.png" width="500" height="">


With Correct TV Levels

<img src="assets/images/Post-Processing/TV-PC-Levels.png" width="500" height="">


DaVinchi Resolve (Curve Adjustment)

<img src="assets/images/Post-Processing/Resolve-Curves-Adjustment-SD-Full-Frame.PNG" width="600" height="">


(**NOTE** BetaMax media releases will have ColourBars at the start for reference setting)


# Test your images on different displays 


Depending on the colour accuracy of your display these images can look bright white in the yellows this is called `white level clipping` you need to adjust your display.

The example here is 2 sRGB photos taken of 2 displays

### This one should be clean and even exposure


<img src="assets/images/Post-Processing/Sony-ILCE-7RM3-2023.01.28-02.16.29.JPG"  width="600" height="">

### This one should look clipped in the right corner

<img src="assets/images/Post-Processing/Sony-ILCE-7RM3-2023.01.28-02.16.00-2.JPG"  width="600" height="">


# So now what? De-interlacing


Today de-interlacing is not a daunting task hard or complex just requires correct handling.

Interlaced video is 2 fields of information that are timed together to make a solid picture to the human eye, ware as progressive video is a solid single frame picture in every single frame.

Instead of wasting time like most YouTube videos will do, 90% of the time today you will use QTGMC, most people used to use dedicated scripts, but today script loading software like StaxRip combine multiple tools and have a very simple and easy to edit workflow alongside telling you whats broken when mistakes are made.

Tapes are 25i PAL / 29.97i NTSC ---> Deinterlacing --> 50p PAL / 59.94p NTSC 

(60i or 30i etc does not exist for analogue formats, it's always 25i PAL 29.97i NTSC)

Movies, Anime etc are 12p and 24p content and can use the IVTC/Anime IVTC filters.

## [StaxRip](https://github.com/staxrip/staxrip/wiki/) - Your new best media friend

[Pre-Made StaxRip Bundle V0.3 - Windows](https://drive.google.com/open?id=1XE_NHKbvzQrS6TcdVpMhSK83U5xL9Ctr&usp=drive_fs) 

(Linux & Wine setup guide coming soon.... here is everything you need up-front one simple windows package with a set of basic templates and a handy list of encoding profiles)


StaxRip has FFmpeg, Avisynth+, Vapoursynth and over 40 tools for muxing, subtitling, and audio timing but one thing it has always provided is a decent visual cropping tool and simple start/end cut mode for the most basic of editing.

It's not a 1-click encoder it's a 5 click and your done encoder.


## Profiles


There are templates for drag and drop de-interlacing & upscaling. 

Profiles for NTSC & PAL with FFV1/ProRes/V210/V410 progressive & interlaced export are available.

PAL:

<img src="assets/images/Post-Processing/StaxRip_FFV1_PAL_Progressive.png"  width="500" height="">


NTSC FFV1 to ProRes HQ Progressive:

<img src="assets/images/Post-Processing/StaxRip_FFV1_ProRes_HQ_NTSC.png"  width="500" height="">

### Layout

Top Left - Input file & info about file

Top Right - Output file & info about file (Turns red on render finish)

Bottom Left - Your filters (manipulators for video)

Centre - Resolution & Aspect ratio control

Bottom - First 2 Audio tracks (4 Channels in 2 stereo tracks is all analogue has anyways)

## Basic Usage 

Crop - This lets you crop using a mouse wheel or dragging margin (to the pixel level of control)

Cut - Preview --> Set your playing position --> HOME for the start point and END for stop point.

If you set multiple cut points it will chop the video up into one cut with those scenes. 



## Always Check and Set Aspect Ratio

If using profiles you only need to flag the aspect ratio correctly as this can change sometimes. 

For 4:3 this will in most cases be `DAR: 1.363636` / `SAR: 1.25` / `PAR: 12:11` inside StaxRip.

### In FFmpeg directly this is `-aspect 1.333333` for 4:3 for example


    1.333333 = 4:3 (Full-Frame with 4:3 as well)

---

    1.777777 = 16:9 (Letterbox Crop or Anamorphic)

---

    1.255555 = 5:4

---

    1.555555 = 3:2 (Full Frame with 16:9 Media)


## What about DVD & Blu-Ray 

While Blu-Ray is defacto due to disk size/cost and better format support we still have profiles for DVD.

We are also working on DVD/BluRay for both NTSC & PAL regions, but `Sony DVD Architect` witch is the last easy to get ''it works'' tool for Blu-Rays takes ProRes HQ that is properly encoded with FFmpeg directly and does not make any compliancy errors that players or software players made in the last 8 years or so should run into. 

# FFmpeg Commands (Universal)

These commands take the FFV1 output and make fully flagged video files that are basic editor compliant and playback compliant.

Replace `input.mkv` and `output.mov` with your desired input file and output name.

## Transcode to ProRes HQ 

PAL (Passthrough)

    ffmpeg -i input.mkv -vf setfield=tff -flags +ilme+ildct -c:v prores -profile:v 3 -vendor apl0 -bits_per_mb 8000 -quant_mat hq -mbs_per_slice 8 -pix_fmt yuv422p10le -color_range tv -color_primaries bt470bg -colorspace bt470bg -vf setfield=tff   -aspect 1.333333 output.mov

NTSC (Passthough)

    ffmpeg -i input.mkv -vf setfield=tff -flags +ilme+ildct -c:v prores -profile:v 3 -vendor apl0 -bits_per_mb 8000 -quant_mat hq -mbs_per_slice 8 -pix_fmt yuv422p10le -color_range tv -color_primaries smpte170m -color_trc smpte170m -colorspace smpte170m -vf setfield=tff -aspect 1.333333 output.mov

----

## Transcode to V210 

NTSC (Passthrough)

    ffmpeg -i input.mkv -c:v v210 -pixel_format yuv422p10le -vf setfield=tff -flags +ilme+ildct -top 1 -color_range tv -color_primaries smpte170m -color_trc smpte170m -colorspace smpte170m -aspect 1.333333 output.mov

PAL (Passthrough)

    ffmpeg -i input.mkv -c:v v210 -pixel_format yuv422p10le -vf setfield=tff -flags +ilme+ildct -top 1 -color_range tv -color_primaries bt470bg -colorspace bt470bg  -color_trc gamma28 -aspect 1.333333 output.mov

## Colr & CLAP Atom Setting (Universal)

If you know what this is then you can thank me for showing it to you, but credit goes to `Wrapscallion (Ty)` on the DD86 Discord for showing me this truly invaluable and easy-to-use cross-platform tool. 

AMCDX Video Patcher [Live Link](https://mogurenko.com/2021/01/29/amcdx-video-patcher-v0-6-7/) / [Archive Link](https://drive.google.com/open?id=1oZbpRDxrBZlvx-nl1FgK722InqhyeLKC) This tool is dead simple to use and allows you to correctly flag recordings colour/timecode information, this allows files to be hardware & industry standard software compatible.

Example of a blank and correctly flagged progressive ProRes HQ exports fir NTSC & PAL.

Blank:

<img src="assets/images/Post-Processing/AMCDXVideoPatcher_Blank.png"  width="600" height="">

PAL:

<img src="assets/images/Post-Processing/AMCDXVideoPatcher_Digital_Tape_Guide.png"  width="600" height="">

NTSC:

<img src="assets/images/Post-Processing/AMCDXVideoPatcher_NTSC_SD_Flags.png"  width="600" height="">


# Page End 


Back Page [RF Capture Decoding Guide](https://github.com/oyvindln/vhs-decode/wiki/RF-Capture-Decoding-Guide) 

Forward Page [Post-Processing Guide](https://github.com/oyvindln/vhs-decode/wiki/Post-Production)