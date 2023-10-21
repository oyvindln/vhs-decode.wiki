# Post Production


## Foreword

After 3 years of working on vhs-decode docs and the surrounding family of projects, I have been developing real world workflows for not only internal use but for everyone else, as there is quite a bit of noise about what's best and what's practical and what tools are out there, this book will help you from the perspective of prosumer who tossed pure time and as little money as possible into the issue.

Unlike most docs witch leave you in the dark and with issues years down the line this will have full data sets of what is used with perma-host links so you have a accurate point of time reference and tools to re-create it with each release of my guides if the links go down, I will ship a hard copy at cost if need be, I believe everyone should have access to tools.

If you like my work feel free to [donate](https://www.paypal.com/donate/?hosted_button_id=5LDFLEY5HZMLY) and share it as I know this will just be torrented if I publish in book form just like any software that is paywalled. 


# Table of Contents


### Oprational Hardware Required

- [System Requirements & Limitations](#requirements)
   - [Recommended Hardware](#system-requirements)
   - [List of Software](#software)

### Oprational Concepts Required

- [Basics of Digital Media]
  - [Container Formats]
  - [Video Codecs]
  - [Delivery Formats]

### Processing of Time Base Corrected Files

- [The Time Base Corrected Format]
  - `ld-process-vbi`    Extracting VBI Metadata Closed Captions & VITC Timecode
  - `ld-analyse`        Reading metadata, adjusting visual metadata
  - `ld-chroma-decoder` Exporting TBC to video cvbs-decode & ld-decode
  - `tbc-video-export.py` Exporting TBC to video vhs-decode
  
### Processing Audio Files

  - `hifi-decode`   Exporting of HiFi audio to digital audio
  - `RTLSDR-Decode` Real-time and post decoding of hifi

### Processing of Video Files

- [Initial Export Encoding]
  - [Making interlaced encodes]
  - [Making de-interlaced encodes]

StaxRip Based Workflow

- [FFmpeg Only Based Workflow]
  - [De-interlacing](#de-interlacing)
  - [Online Production Standards]
  - [Mastering for 10-bit BT.2020 "HDR"]
  - [Audio Handling and Standards Compliance]
  - [StaxRip & FFmpeg, Avisynth, Vapopursynth]

### Mastering for Archival

- [Preservation / Archival / Distribution]
  - [Data formatting & File Systems]
  - [Preparing your project data]
  - [Blu-Ray M-Discs & UDF Formatting]
  - [Finalising and Indexing Media for Archival]

## Mastering for Online Publishing

1. The Pains of Compression
2. Uploading to Odyssey
3. Uploading to YouTube

### Incompetence to Avoid

1. Interlaced files uploaded online
2. OBS Studio & Progressively Recorded Interlaced Files
3. Killing slow FFmpeg developers is not always the final solution.

# System-Requirements

The decoding is CPU bound and does not use any GPU or graphics acceleration currently using 4~8 threads per decode task, so CPU clock/cache speed is currently the only gains to be had via hardware this is not partially intensive but not particularly well optimised to use multiple threads.

With de-modulation and generation to TBC currently its speed is 2~4fps on X86 standard high end consumer hardware from 2012-2022 however 5~10fps has been possible.

This speed is dependent on the sample rate of the signal 40msps is far more then the safe 20msps required for VHS for example.

Although higher end hardware is better for handling codecs and editing in standard post software workflows as will be described.


## Recommended Hardware


Laymans: 2008-2012 Era High End / 2015-2017 Mid Range / 2020's Midrange

* CPU: Intel i7/i9 / Ryzen 7/9 / Apple M1/M2 Silicone

* RAM: 8GB Bare Minimum / 32-64GB Optimal

* Storage Capture/Working: 1-4TB SSD & 8-22TB 7200/10000 RPM HDD drives.

* Storage Cold/Archival: M-Disc & DataLifePlus 25/50/100GB & Sony 128GB discs

**Note 01:** NVME Industrial Intel Sata SSD's are much more affordable and cross system flexible.

**Note 02:** Google business plans and using the unlimited* "shared drives" might be more cost effective to users with high bandwidth networking 100mbps+ as it negates the risk of managing 100-400GB+ files and costs around the price of 8TB WD drive per year just a suggestion always keep local copy's if possible.

**Note 03:** GPU Support. This will come later down the line when code is more refined there is currently experimental branch of LD-Decode witch supports this.


# The Time Base Corrected format


The TBC format uses generic `GREY16` formatting so 16-bits greyscale and 16-bits Chroma this contains full 4fsc digitised and time base corrected composite video, in either combined or Y+C separated files, as such we call this aptly digital composite and digital s-video with QAM modulated chroma as they are also via hardware DAC stable playable files to analogue.

`filename.tbc`

`filename_chroma.tbc`

`filename.tbc.json`

`filename.log`


## ld-process-vbi


Run with `ld-process-vbi input.tbc` extracts data in the vertical blanking area, that is within above active spec or out of spec like drifted off into the left or right.

This Currently supports

* VITC - SMPTE Vertical Interval Timecode
* Closed Captions - PAL or NTSC based closed captions

`ld-procress-vits` does the same thing but for test signals this can give you white SNR data as well.
























# StaxRip & FFmpeg, Avisynth, Vapopursynth

[Avisynth Install Docs](https://github.com/AviSynth/AviSynthPlus/blob/master/distrib/docs/english/source/avisynthdoc/contributing/posix.rst)





## FFMPEG Install

Firstly you want to install FFMPEG into `PATH` this allows you to use FFmpeg system wide

### Linux:

    sudo apt get ffmpeg

### Windows:

Install [Chocolatey](https://chocolatey.org/install#individual)

Open PowerShell as Administrator

    Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

Then just copy paste, FFmpeg will be installed into path as usable system wide without .exe needed on commands.

`choco install ffmpeg`

# SMPTE VITC Timecode Restoration

Huge thanks to Adam Sampson (atsampson) for implementing VITC support to `ld-process-vbi`

Due to minimum contrast requirements for the FFMPEG filter to detect VITC correctly its recommended to conform video as such.

For VITC extraction its recommended procedure to export an higher contrast grey scale output.

As noted in this discord thread https://discord.com/channels/665557267189334046/665834485975351307/964071812025692220

SVHS/BetaCam etc normally will have clean enough signal to have fully readable VITC.

# Checksum and Data Backup

As we are dealing with upto TB's of data for some people, its critical to use standard checksum and backups as much as possible.

[RapidCRC Unicode](https://github.com/OV2/RapidCRC-Unicode) has been selected as the defacto open source software tool due to ease of use as extensive support list of hashing methods.

**SHA3-512** - Is a reliable baseline as this guide follows the done once and safe then sorry aspect.

Checksuming at directory level and individual file is the set standard with currently 2 passes of checksum generation of data and after processing of data.

[Rapid CRC (Windows)](https://www.ov2.eu/programs/rapidcrc-unicode) & [Tera Copy (Windows & MacOS)](https://www.codesector.com/teracopy)

[GTK Hash (Linux / Universal)](https://github.com/tristanheaven/gtkhash/releases)

# Examining Files with Audacity & Audition

The `--ogg` flag for flac to use the Ogg transport layer.

The for direct sample inspection use the following

Audition/Audacity: File -> Import -> Raw Data...

9954tony — 17/08/2021
if you use FLAC with big samples and try to make .WAV file (default I think), it will abort with a "file too big" (the .WAV). if you use the --ogg it works fine:

ls *.r8 |xargs -I % bash -c 'flac -8 --sample-rate=28636 --sign=unsigned --channels=1 --endian=little --bps=8 % --ogg'

will FLAC+OGG all .r8 files in current directory.

Note Its recommended to set your cache disk to a dedicated SSD for Audition as not to zero fill your application install.

Capture Control

[DomesDayDuplicator Windows Build](https://github.com/TokugawaHeavyIndustries/DomesdayDuplicator-WinBuild)

[DomesDayDuplicator Linux Build](https://github.com/simoninns/DomesdayDuplicator)


# DomesDayDuplicator


Domesday Duplicator's capture GUI this can create a bit-stream of 10-bit unsigned integers produced by the
with the .lds file extension or 16-bit signed its user selectable.


# Macrovison Copy Protection


While decode can skip over this in some tapes due to the variations and lack of documentation on the Macrovison standards this is a hit and miss situation to be documented on a tape by tape basis with some causing major issues with the bottom lines of tapes however the filtering ability improves every few updates


# Recommended Software (Windows & Linux)


K-Light Codec pack mega this will give you a full set of codecs on Windows systems and the light weight and easy to work with MPC Media Player Classic player.

`Media Info` & `Media Info Lite`

`VLC` - an very popular and multi use player/network/encoder

`Audacity` & `Audition` - Audio manipulation and RAW sample inspection

`StaxRip` - Full FFmpeg/Avisynth/Vapopursynth GUI assisted scripter and encoder with 60 tools in one for metadata editing and video conversion.

`Lossless Cut` - Lightweight FFmpeg based NLE good for quick muxing and cutting.

`DaVinci Resolve Studio` - Editing, Colour Grading, Audio Mastering.


# Basics of digital video


## Codecs 

These fall into pretty clear types

`Lossless`, `Lossless Compressed`, `Visually Lossless`, `Lossy`. 

For example `V210` is lossless YUV and `R410` is lossless RGB, `ProRes HQ` is visually lossless, and `FFV1` is lossless compressed, with `FLAC` notably being 2:1 ratio lossless compressed for audio files, and lossy `AVC/H.264` but image quality to bitrate has gotten better with `HEVC/H.265` and the new `AV1` however the less compressed a codec is the less compute power it requires to playback.

When people talk about a `mp4` file they generally are encoding a video codec like AVC/H.264 to that container without knowing context past higher bitrate good and lower means mushy video which is why lossy codecs should never really be used for analog media as FFV1 8-bit is smaller then even DVCPro50 an common lossy capture codec.

## Containers 

These fall into 3 main types

`Headerless` & `Header-Dependent` (and audio/video)

Containers like Matroska or `.mkv` are a lot better then MPEG-4 `.mp4` or QuickTime `.mov` for good reason, its headerless which means if a chunk of data gets damaged the entire file is not lost only the affected frames which makes it a far more practical container for archives ware as the former have a header/atom which if damaged makes the video stream non-usable without recovery so muxing or rehousing the files data to such containers is standard practice for archive and cold storage.

There is key terms here in standard video world, 

`Mux` & `Muxing` is to change a format without altering its content, 

`Encode` & `Encoding` is to generate media.

`Re-encode` is to convert media that has been generated.

`Decode` is to playback the media.

Hardware codecs are also a thing but its outside of the scope, but hardware supported codecs does affect playback support on devices.


## Compression

Expanded on a quote from Stefan Neal

"Uncompressed" = No Compression...

"Losslessly Compressed" = Compressed like ZIP/RAR etc. Where you reduce file sizes but retain 100% of the original file and can recreate it lossless like FLAC or FFV1.

"Visually Lossless" = Invisible to the naked eye but some information has been irretrievably lost and the original content can't be recreated perfectly.

"Near Visually Lossless" = Very good compression that only static image pixel peeping comparison with the original will really allow you to see any difference etc.

"Lossy" = Loss of quality and data information in trade of total data size of the file.

# Containers

Container formats are a single file witch has data from audio/video/subtitles to timecode & cover art

`.mov` - Apple QuickTime Container

`.mxf` - Material eXchange Format


## Mastroska

Family of containers

`.mkv` - Matroska Container

`.mk3d` - 3D Video.

`.mka` - Audio 

`.mks` - Subtitles


## Digital Tape Era Codecs

`.avi` - Audio Video Interleave - Generic Capture/Ingest Container

`.dv` - SD Video

`.m2ts` - HD/HDV Video

# Codecs


R210 (RGB) & V210 (YUY) - Uncompressed

FFV1 - Lossless Compressed

CDNG/DPX - Lossless Compressed (frame sequence & separate audio)

DNxHD 444 RGB / ProRes 4444 XQ - Visually Lossless

DNxHD 220x / ProRes HQ - Near Visually Lossless

AVC/H.264 & HEVC/H.265 AV1 & VP9 - Lossy Compressed

In terms of archival R210/V210 & FFV1 are todays go to codecs in AVI/MXF/MKV containers your master archive should end up in one of these formats.

In terms of acceptable "visual viewing quality" you can get away with ProRes LT at 24mbps interlaced or de-interlaced depending on intended viewing device/platform.


# Timecode


There is many flavors of standard timecode in fact this is the most painful thing to handle with open-sorce software

### SMPTE TimeCode

SMPTE S12M / 12m-1 / 12m-2

VITC - Vertical Interval TimeCode (Blocks of TC data in VBI area that look like white lines)

LTC  - Linear Time Code (Modulated Audio Signal)

Digital Stream - Wrapped inside container format with A/V streams

### Digital TimeCode Wrappers

SMPTE TC Timecode

QuickTime Timecode

MXF Timecode (SMPTE 436M)

### Digital Timecode On Digital Tapes

Ancillary Sub-Time Timecode (SMPTE 291M)

This applys to DV/DVCam with runtime timecode (SMPTE 376M)

Ware as DVCPro/HDV have runtime/freerun timecode or "full TC" abbilitys (SMPTE 376M)

### How timecode is a endless nightmare

Vertical Ancillary Data Packets (VANC) (SMPTE 376M)

Horizontal Ancillary Data (HANC) (SMPTE 376M **??????????**)



https://www.google.com/search?q=SMPTE+S436M&rlz=1C1GCEA_enGB1033GB1033&sxsrf=AJOqlzWooUg5jlsXwmTamlvoj1aeJsAUVg%3A1676343404583&ei=bPjqY8KlI8mEhbIP95ac2A4&ved=0ahUKEwjCi5vpgZT9AhVJQkEAHXcLB-sQ4dUDCBA&uact=5&oq=SMPTE+S436M&gs_lcp=Cgxnd3Mtd2l6LXNlcnAQAzIFCAAQogQyBQgAEKIEMgUIABCiBDIFCAAQogQyBQgAEKIEOggIABCiBBCwAzoKCAAQHhCiBBCwAzoHCAAQHhCiBDoECCMQJ0oECEEYAUoECEYYAFCWBVi5EWCSE2gCcAB4AIABqAGIAcEFkgEDMy40mAEAoAEByAEEwAEB&sclient=gws-wiz-serp



https://standards.globalspec.com/std/38235/SMPTE%20ST%20436M


https://gist.github.com/dericed/027aef245cf4623eea5eda62c3a02008#file-smpte_docs_in_archive-org-md

https://blog.frame.io/2022/07/11/reinventing-timecode-for-the-cloud/


https://en.wikipedia.org/wiki/Ancillary_data

https://kb.fab-online.com/0070-fabsubtitler-videofiles/00020-timecodeinvideofiles/


https://github.com/Upipe/upipe



## 8mm & Super8 Film

Scanner [Gugusse Roller](http://www.deniscarl.com/dokuwiki/doku.php?id=start) / [Examples](https://www.youtube.com/@GugusseRoller/videos)

## Older Film Development Services

https://www.pro8mm.com/products/outdated-film-stock-processing

https://super8.nl/en/contact-2/shipment-instructions/



## Wisper AI

IOS [Hello Transcribe by Ben Nortier](https://apps.apple.com/za/app/hello-transcribe/id6443919768)



https://www.youtube.com/watch?v=HSVjz4FPKzM



--------


## Transcoding for editing

FFV1 to V210

V210 to FFV1

V210/FFV1 to ProRes

FFV1 to AVC/HEVC (H.264/H.265)


--------


# De-interlacing

What is interlacing?

Well its an compression technyeqic using seprated frame information

There is **3 things to keep in mind with any de-interlacing**

Framerate is your interlaced media 50i (25i) or 59.97i/60i (29.97i or 30i)

Sorce Framerate is your content 24p or 12p (Movies/Anime/Framecell Animation)

There is motion adaptive, frame reductive, pulldown types of de-interlacing.

## Limitations of de-interlacing

FFmepg has [bwdif](https://ffmpeg.org/ffmpeg-filters.html#bwdif) & [w3fdif](https://ffmpeg.org/ffmpeg-filters.html#w3fdif)

AviSynth has [QTGMC](http://avisynth.nl/index.php/QTGMC) The best motion adaptive de-interlacer avalible today.

Inverse Telecining (IVTC) (24p Content) [TIVTC](http://avisynth.nl/index.php/TIVTC) & [AnimeVITC](http://avisynth.nl/index.php/AnimeIVTC)


DaVinci Resolve Neural Engine De-interlacer

Deinterlace quality:

(only available in Studio version) A fourth group of settings lets you choose
the quality/processing time tradeoff when deinterlacing Media Pool clips using the Enable

Deinterlacing checkbox in the Clip Attributes window. There are two settings:

Normal: A high-quality deinterlacing method that is suitable for most clips. For many clips,
Normal is indistinguishable from High. Normal is always used automatically during playback in
Resolve.

High: A more processor-intensive method that can sometimes yield better results, depending
on the footage, at the expense of slower rendering times.

DaVinci Neural Engine: This option uses the advanced machine learning algorithms of the DaVinci Neural Engine to analyze motion between the fields of interlaced material and
reconstructs them into a single frame. This option is very computationally intensive but, ideally,

will deliver an even more aesthetically pleasing result than the “high” setting.


## FFmpeg

https://superuser.com/questions/834244/how-do-i-name-an-audio-track-with-ffmpeg

https://www.thepostprocess.com/2019/09/24/how-to-deal-with-levels-full-vs-video/









# Thank You's












# Refrances

