# Introduction

This document breaks down standards, methods, concepts, form the broader A/V industry to the family of decoding projects.


## Acronyms & Thermology's:


Please Read The [Acronyms Guide](Acronyms-Guide) for details.

`ADC` = Analogue Digital Converter

`DAC` = Digital Analogue Converter

`MSPS` = Million Samples Per Second

`RF` = Radio Frequency

`FM` = Frequency Modulated

`xxxuf`/`xxxnf` = Capacitor

`xxxOhm` = Resistor

`SDI` = Serial Digital Interface (BNC Connector Used)


## Summary


Now most prosumer/broadcast VHS 1980's tape deck hardware was analogue with 7-8bit ADC digital processing to a DAC to tape, essentially true "analogue" died in the 1980's with some form of digital ish handling happening, what does this mean? past the 10bit ADC at 40MSPS (DomesDayDuplicator's Spec) it wont make a major difference as even the CX cards stock captures in the standard 4fsc in 16-bit samples.

This is ware I say CX Cards are the cheep and dirty approach and the DomesDayDuplicator is not perfect but if you consider total cost of an conventional S-Video capture setup its cost effective for use across multiple formats and systems.

But some will make an argument that 14-16bit ADCs at 40msps is better for technical accuracy in an absolute sense yes its better but in terms of reality's its beyond the scope of 1:1

(S)VHS Media only goes upto 7.4Mhz rounding to 8Mhz for headroom in the sideband 1MHz = 2Msps for accurate sampling so you only need 16msps or the 4fsc 17.7msps PAL & 14.3msps NTSC


# How does modulation work


https://en.wikipedia.org/wiki/Quadrature_amplitude_modulation


## Video Formats & Sampling 


| **Type PAL/NTSC** | **Video Resolution** | **FM Deviation** | **Freq. Range**     | **Minimum ADC Required** |
|-------------------|----------------------|------------------|---------------------|--------------------------|
| VHS               | 240 lines            | 1.0 Mhz          | 3.4-4.4 Mhz         | 16msps / 20msps Safe     |
| SVHS              | 400 lines            | 1.6 Mhz          | 5.4-7.4 Mhz         | 24msps / 28msps Safe     |
| Video 8           | 255 lines            | 4.2-5.4MHz       | Unknown?            | 16msps / 24msps Safe     |
| Hi8               | 415 lines            | Unknown?         | Unknown?            | 20msps / 28msps Safe     |
| UMatic            | 250 lines            | Unknown?         | 4.8-7.2 Mhz         | 20msps / 28msps Safe     |
| 1’’ Type C        | 300 lines            | Unknown?         | 4.2-6 Mhz           | 28msps / 40msps Safe     |
| Beta 1            | 250 lines            | 1.3 Mhz          | 3.5-4.8 Mhz         | 18msps / 20msps Safe     |
| Beta 2/3          | 240 lines            | 1.2 Mhz          | 3.6-4.8 Mhz         | 18msps / 20msps Safe     |
| Super Beta        | 285 lines            | 1.2 Mhz          | 4.4-5.6 Mhz         | 24msps / 40msps Safe     |
| BetaCam SP        | 340 lines            | 0.5 Mhz          | 5.5.8.8 MHz         | 28msps / 40msps Safe     |
| ED Beta           | 500 lines            | 2.5 Mhz          | 6.8-9.3 Mhz         | 28msps / 40msps Safe     |
| DigiBeta SX       | 608/507 lines        | N/A Digital      | 6.75/13.5 - 27 Mhz  | SDI - Does not apply     |
| D1                | Full NTSC/PAL        | N/A Digital      | 6.75/13.5 - 27 Mhz  | SDI - Does not apply     |
| D2                | Full NTSC/PAL        | N/A Digital      | 14.3 Mhz / 17.7 Mhz | SDI - Does not apply     |
| D3                | Full NTSC/PAL        | N/A Digital      | 14.3 Mhz / 17.7 Mhz | SDI - Does not apply     |
| TBC PAL           | 1135x625 pixels      | N/A Digital      | 17727262 Hz         | Digital DAC Only         |
| TBC NTSC          | 910x525 pixels       | N/A Digital      | 14118181 Hz         | Digital DAC Only         |











| **Type PAL/NTSC** | **Minimum ADC Required** |
|-------------------|--------------------------|
| VHS               | 16msps / 20msps Safe     |
| SVHS              | 24msps / 28msps Safe     |
| Video 8           | 16msps / 24msps Safe     |
| Hi8               | 20msps / 28msps Safe     |
| UMatic            | 24msps / 28msps Safe     |
| UMatic SP         | 28msps Safe              |
| EIAJ              | 16msps / 20msps Safe     |
| Philips VCR       | 18msps / 20msps Safe     |
| Philips V2000     | 18msps / 20msps Safe     |
| 1’’ Type C        | 28msps / 40msps Safe     |
| Beta 1            | 18msps / 20msps Safe     |
| Beta 2/3          | 18msps / 20msps Safe     |
| Super Beta        | 24msps / 40msps Safe     |
| BetaCam           | 28msps / 40msps Safe     |
| BetaCam SP        | 28msps / 40msps Safe     |
| ED Beta           | 28msps / 40msps Safe     |
| DigiBeta SX       | SDI - Does not apply     |
| D1                | SDI - Does not apply     |
| D2                | SDI - Does not apply     |
| D3                | SDI - Does not apply     |











## HiFi Formats & Sampling


| **Tape Format** | **HiFi Resolution** | **FM Deviation** | **Frequency Range**                                                                |
|-----------------|---------------------|------------------|------------------------------------------------------------------------------------|
| VHS & SVHS      | 20Hz ~ 20Khz        | 10~200khz        | Left 1.3Mhz / Right 1.7mhz                                                         |
| Video 8 & HI8   | 20Hz ~ 20Khz        | Unknown          | Left 1.5Mhz / Right 1.7Mhz                                                         |
| Beta & ED Beta  | 20Hz ~ 20Khz        | Unknown          | Left is 1.38Mhz A head & 1.53Mhz B head / Right is 1.68Mhz A head & 1.83Mhz B head |

# Understanding Broadcast SDI Standards

SMPTE 259M "SD" SDI

The goal of SMPTE 259M is to define a serial digital interface (based on a coaxial cable)

There are 4 bit rates defined, which are normally used to transfer the following standard video formats:

| SMPTE SDI Variant | Bitrate    | Aspect Ratio | Total Lines (per frame) | Active Pixels (per line) | Active Lines | Frame Rate |
| ------------------|------------| -------------|-------------------------|--------------------------|--------------|------------|
| SMPTE 259M-A      | 143 Mbit/s | 4:3          | 525                     | 768                      | 486          | 59.94i     |
| SMPTE 259M-B      | 177 Mbit/s | 4:3          | 625                     | 948                      | 576          | 50i        |
| SMPTE 259M-C      | 270 Mbit/s | 4:3 or 16:9  | 525                     | 720                      | 486          | 59.94i     |
| SMPTE 259M-C      | 270 Mbit/s | 4:3 or 16:9  | 625                     | 720                      | 576          | 50i        |
| SMPTE 259M-D      | 360 Mbit/s | 16:9         | 525                     | 960                      | 486          | 59.94i     |

## NTSC 480i 

| NTSC 480i | RP202, A/53A    | EIA-861B, DVI, HDMI   | IEC 61384-2, BT.1618, ST314M (DV) |
|-----------|-----------------|-----------------------|-----------------------------------|
| Field 1   | 23-262          | 22-261                | 23-262                            |
| Field 2   | 286-525         | 285-524               | 285-524                           |
| Frame     | 45-524          | 43-522                | 44-523                            |
| Order     | TFF             | TFF                   | BFF                               |

488 is used because it pads (with black) to mod8 for some historical reason.

# Understanding TBC Format Standards

Digital TBC is in `GREY16` an uncompressed 16-bit unsigned header-less composite video signal with the `.TBC` extension, with a `.JSON` descriptor file.

| TBC Variant | Frequency   | Bitrate    | Aspect Ratio | Total Lines (per frame)  | Active Samples (per line) | Active Lines | Frame Rate |
| ------------|-------------|------------|--------------|--------------------------|---------------------------|--------------|------------|
| NTSC        | 14318181 Hz | 453 Mbit/s | 4:3 or 16:9  | 525                      | 760                       | 488          | 29.94i     |
| PAL         | 17727262 Hz | 560 Mbit/s | 4:3 or 16:9  | 625                      | 928                       | 576          | 25i        |

## Formats 

There are 2 formats, full composite this has chroma and luma data 

Interlaced Signals are Top Field First.

#### Full TBC Composite Signal 

1135x625 For PAL (17727262 Hz) (25i / 50i) (560mbps) (4.2GB/min) (252GB/hour)

910x525 For NTSC (14318181 Hz) (29.97i / 59.94i ) (453mbps) (3.4GB/min) (204GB/hour)

#### Full "SD" Standard Video Resolution:

* **720x576 PAL**

* **720x480 NTSC**

#### Decode "SD" Standard Video Resolution:

* **928x576 PAL**

* **760x488 NTSC**

#### Full-Frame "4fsc" Composite Signal:

* **1135x625 PAL**

* **910x525  NTSC**

#### Suitable Output Formats (Codecs)

* FFV1 10-bit 4:2:2 .mkv

* V210 10-bit 4:2:2 .mov

* ProRes HQ 10-bit 4:2:2 .mov

* ProRes 4444XQ 10-bit 4:4:4 .mov

* V410 10-bit 4:4:4 .mov


S-Video is a signal separated transport standard for cabling with 4 wires 2 pains of signal & ground with one pair being baseband luminance signal and the outher pair being modulated chrominance data, this allows colour to not have any interference in transit.

40mhz CX card is just a CX card with an `ABLS2-40.000MHZ-D4YF-T` crystal allowing for 40msps of sampling or 20mhz of bandwith in 8-bit mode and 20msps or 10mhz of bandwith in 16-bit mode. 

# Hi8 and Betacam, Betamax etc

These are RF on tape and can also be recorded and decoded in the future.

Find PB on a camcorder and its recommended to use an DDD for this due to the quality of signal on tapes being of higher quality.

PAL:  14.187 MHz

NTSC: 14.318 MHz

# What's A Tape Generation?

Camera - Video Feed - Original Tape - Tape Playback - Tape Record to Cassette in VCR (Information Loss)

In analogue systems (including systems that use digital intermediate handling), generation loss is mostly due to noise and bandwidth issues in cables, amplifiers, mixers, recording equipment and anything else between the source and the destination. 

Poorly adjusted distribution amplifiers and mismatched impedances can also make these problems even worse.

Repeated conversion between analogue and digital can also cause drastic loss.

Even with broadcast decks and TBC's some had direct RF output but losses always occurred industrial releases had an digital buffer sending the same signal over and over but with each playback of magnetic tape there is quality loss and each copy from original master tape to another has even more losses

If your going into this for family archive tapes and they are clean and confirmed stable with a few sec of testing per each tape its recommended to only do 1 conventual capture for index and then RF capture test and repeat RF capture if dropouts VCR's should be cleaned per each tape run and tapes should be cleaned if possible.

# CX Cards and 8-bit Samples and 16-bit Samples?

More bits means more dynamic range in simple terms, however this has practical limits in the real world for archival you want as much oversampling as practical this is why 8-bit vs 10-bit is negligble 

# VHS Digital Equivalents:

But this is just the tape format, if a low reasolution sensor or video tube is used on a camcorder then it will look terrible no matter what.

01. PAL:

VHS   335×576*

S-VHS 560x576*

02. NTSC:

VHS   333×480*

S-VHS 560x480*

Approximate: *

# Signal Standards:

VHS Frequencies:

* Total Video Signal Range: 3mhz-8Mhz

* Total Audio Signal Range: 20hz - 20khz

* Modulation Type: FM, QAM

* Control Signal: 25Hz PAL 30Hz NTSC

SVHS Frequencies:

* Total Video Signal Range: 5.5mhz-10Mhz

* Total Audio Signal Range: 20hz - 20khz

* Modulation Type: FM, QAM

* Control Signal: 25Hz PAL 30Hz NTSC

# PAL & SECAM Standards:

VHS frequencies

3.8 MHz synch tip.
4.4 MHz subcarrier.
4.8 MHz peak white.

* 5.4 MHz synch tip.
* 5.5 MHz subcarrier.
* 7.0 Mhz reference white.
* 7.4 MHz peak white.

# NTSC Standards:

VHS frequencies:

* 3.4 MHz synch tip.
* 3.5 MHz subcarrier.
* 4.4 MHz peak white.

S-VHS frequencies:

* 5.4 MHz synch tip.
* 5.5 MHz subcarrier.
* 7.0 Mhz reference white.
* 7.4 MHz peak white.

in VHS, reference sync is 3.4 MHz in NTSC and 3.8MHz in PAL, while reference white is 4.4MHz in NTSC and 4.8MHz in PAL

in SVHS, reference sync is 5.4MHz and reference white is 7.0MHz

# HiFi FM 

### VHS HiFi

Left 1.3Mhz / Right 1.7mhz

### Video8 & Hi8 HiFi

Left 1.5Mhz / Right 1.7Mhz

### Beta HiFi

Left is 1.38Mhz A head & 1.53Mhz B head

Right is 1.68Mhz A head & 1.83Mhz B head

# VITS & VITC Signals

What is **V**ertical **I**nterval **T**ime**C**ode (VITC)

https://en.wikipedia.org/wiki/Vertical_interval_timecode


Example of a VITC Readout in HH.MM.SS.FF

     frame:0    pts:7920    pts_time:0.088
     timecode=00:00:06:10
     lavfi.readvitc.tc_str=01:03:02:24
     frame:1    pts:11520   pts_time:0.128
     lavfi.readvitc.found=1
     lavfi.readvitc.tc_str=01:03:03:00

At the top of the visible image there is dots and dashes these represent bits of data that can embed timecode data for absolute position of media on a tape.

How to Generate VITC?

[Unai.VITC](https://github.com/unai-d/Unai.VITC)

Formats like Hi8 and SVHS when recorded on a higher end device will normally have VITC it looks like this

FFMPEG 11.188 readvitc (filter)

Read vertical interval timecode (VITC) information from the top lines of a video frame.

This is for normal 720x608 archive feeds ware the top VBI data is exposed or full-frame archives

To export an VITC readable file:

`ld-chroma-decoder --ffll 2 --lfll 308 --ffrl 2 --lfrl 620 input.tbc`

Exports VITC Timcode to a text file:

`ffmpeg.exe -i testfile.mpg -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -`


# 4fsc & 8fsc Explanation

4fsc & 8fsc = 4 or 8 times sampling frequency of sub carrier or video source in layman's terms 2x signal oversampling

Nyquist Theorem is good to keep in mind to replicate an signal you must sample at 2 times the bandwidth more sampling gives more accuracy but at needless cost hence why 20msps is the nice fixed rounded standard that should be aimed for with Tape media.

So today you have `4fSC PAL 17.7 MHz` & `4fSC NTSC 14.3 MHz` this is what all analogue to digital converters that are off shelf are generally set to use for analogue to digital sampling wise and then scaling the frame to the 200/400 line feeds to full SD standard compatible resolutions before digital software processing.

For Example the CX2388x chip card's can do a little over 4fsc on stock and more so with a 40Mhz modified card.

In Context to MSPS 1mhz = 1msps 2msps = 1mhz of accurate sampling of said range of bandwidth

28.6 MHz 08-bit - Stock Card

14.3 MHz 16-bit - Stock Card

17.9 MHz 16-bit - Stock Card

40.0 MHz 08-bit - Modified Card

20.0 MHz 16-bit - Modified Card


# Video On Tape & Decoding


Most of the tape formats with colour under are both FM and AM channel carriers at the same time.

Both tape and the laserdisc medium have enough analogue bandwidth to store more than one RF channel.

Tape using colour under stores the chroma as QAM, which is just AM but it can carry two values keeping the analogue bandwidth of the channel almost the same.

There is four channels on the main tape track with colour-under and HiFi stereo. 

* Luma (FM) 
  
* Chroma Downconverted (QAM)
  
* HiFi (FM) 2 Signal Carriers for Stereo


Most of the tape formats with colour under are both FM and AM channel carriers at the same time.

Both tape and the laserdisc medium have enough analog bandwidth to store more than one RF channel.

Tape with color under stores the chroma as QAM, which is just AM but it can carry two values keeping the analog bandwidth of the channel almost the same.

There is at least four channels on the main tape track with color under and HiFi stereo. Luma (FM), downconverted chroma (QAM), and the two HiFi (FM) for the stereo audio.

QAM or Quadrature amplitude modulation is a set of signal modulation methods used by Tape Media systems in the analouge veration

In the digital domain 4:2:2 chroma sampling delivers approx. twice the chroma bandwidth of full studio PAL and NTSC composite signals and around 4 x the bandwidth of NTSC & PAL broadcasted signals.

The TBC format offers a 4:4:4 YUV or RGB uncompressed output for encoding to video but normally 4:2:2 YUV is used for practical usage.

# D-VHS & ADAT Digital on VHS & W-VHS

https://discord.com/channels/665557267189334046/665834485975351307/719685733488656467

in VHS, reference sync is 3.4 MHz in NTSC and 3.8MHz in PAL, while reference white is 4.4MHz in NTSC and 4.8MHz in PAL

in SVHS, reference sync is 5.4MHz and reference white is 7.0MHz

Though that graph is in reference to VHS

This applys to both NTSC & PAL 

https://discord.com/channels/665557267189334046/665834485975351307/719461377877475349

D-VHS in Europe was very different to D-VHS in the US

In the US it was primarily a storage system for ATSC MPEG2 transport streams - and in some cases D-VHS decks sold in the US didn't have MPEG2 encoders in them (instead they recorded the pre-MPEG2 encoded streams received by external ATSC tuners)

As a result D-VHS was one of the only ways to record and timeshift ATSC HD broadcasts (in a pre-Tivo era)

In Europe D-VHS was selling to an SD-only market - and as a result it had SD MPEG2 encoders and decoders and was instead sold as a better quality VHS deck with much, much longer record times at decent quality.  

The major failing ISTR was that they only had composite/s-video IO, when digital TV set top boxes had RGB SCART outputs - so you couldn't timeshift to D-VHS in full quality (and had to put a composite or s-video footprint in the path - hammering picture quality)

In the US the D-VHS decks used Firewire for MPEG2 transport stream I/O

In Europe I think one deck had Firewire - but this was for the very different purpose of letting you copy DV camcorder material to D-VHS in the digital domain

# A DdD that's perfect

USB 3.0 to 3.1 Gen2 / Thunderbolt 3 (USB 4.0 Board)

Video End

1x 40msps @ 10-bit (Video RF) + 1 bit trigger (For sampling head switch etc)

Audio End

1x 20msps @ 10-bit (HiFi-RF)
2x 192khz @ 32-bit (Linear Tracks)

Control Signal End

1x 5msps Head Switch Signal
1x 5msps Control Track

# Exurbs form, Digital Video And HDTV Algorithms And Interfaces 1st edition 2003 by Charles Poynton

When digital information is
processed or transmitted through
analogue channels, bits are coded into
symbols that ideally remain independent.
Dispersion in this context is
called intersymbol interference (ISI).

Many digital technologists use the term bandwidth to
refer to data rate; however, the terms properly refer to
different concepts. 

Bandwidth refers to the frequency of signal content in an analogue or digital signal.

Data rate refers to digital transmission capacity, independent of any potential signal content. 

Example:

A typical studio SDTV

signal has 5.5 MHz signal bandwidth and 13.5 MB/s data rate 

The terms are obviously not interchangeable.

# Colour Under Tape Formats

# JVC 1/2inch

# 

# Sony 8mm 

## Video 8

## High 8 (HI8)

# Refrances

Reference Checking and Captures

<https://discord.com/channels/665557267189334046/665834485975351307/840381824043319298>

PVM/BVM Sony monitor to use cross pulse mode.

<https://www.howtogeek.com/671422/how-to-use-tmux-on-linux-and-why-its-better-than-screen/>
<https://www.thedpp.com/as-11/as-11-overview>
<https://www.amwa.tv/as-11-uk-dpp-sd>




# Technical Ac


## Rec. 601

Unifyed SD or 625/50 PAL 

This is the British/European stanard for analouge video.

In digital context this defines colour space.

## SMPTE 170M

Unified SD or 525/60 NTSC 

The North American standard for analouge video.

In digital context this defines colour space.

## Rec 709 

Unified HDTV 1280x720/1440x1080/1920x1080 HD

Globally Adopted Standard.

## YUV / RGB / YCbCr / YPbPr / UV(IQ)

These are ways image information is representend.

Just read this [YUV and luminance harmful - Charles Poynton](https://web.archive.org/web/20180906005931/http://poynton.ca/PDFs/YUV_and_luminance_harmful.pdf)



## Understanding Analouge Video Signals




image add here of signal range


Because ld-analyse lifts the blacks to show you the syncs. (edited)

Syncs are well below black level

In ld-analyse the bottom of syncs = black.  In normal video then blanking (or in North America blanking+7.5IRE) = black.

That's why video always has grey black levels when you look at it in ld-analyse - it's lifted (i.e. black levels are shown as grey) (edited)

The reason ld-analyse does that is so that you can look at the whole dynamic range of the composite signal - not just the video portion of it.

The graph I posted is for North American NTSC so you can see black level is a bit above blanking

In PAL and Japanese NTSC Black and Blanking are at the same level