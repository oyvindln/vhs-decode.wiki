**CVBS** an abrevation,

**C**omposite **V**ideo **B**aseband **S**ignal. (also lesser used: colour, video, blanking, and sync)

**S-Video** is just Lumanance in Baseband and Chromance modulated this minimizes colour interference during transport in a 4-pin and shielded S-Video cable or 2 BNC cables then the chroma is demodulated at the input device level, there are 3 versions of this standard.

**Baseband** means a de-modulated signal off a recorded medium or a non-modulated live signal directly off a camera or media generation device.

Baseband signals are ready for direct use for audio this means a speaker and for video used to be an analogue video tubes CRT's in an analogue TV set now its an analogue to digital converter

Composite analogue video signals have been used from the pre-digital era to early digital equipment, developed in the 1950s and in full use from the 1960s to even today analogue systems using the Yellow RCA jack on consumer equipment and a BNC jack on prosumer/broadcast equipment.

Currently, this decoder will work just fine with stable signals and live media.

# Capturing RAW CVBS

The DomesDayDuplicator's input filtering is not suited for said signal range, C401 Ideally needs to be replaced with an 0805 3.3uf capacitor.

CX Cards can try to switch back into standard mode causing wavy & jiggling frames if the card is in 16-bit modes and in a fixed low gain state it is possible to get a clean stable capture. 

There is also using a T adaptor to feed a secondary signal via waveform generator to keep CX Cards in raw output mode, then in post to low pass filter it and then process the signal with CVBS decode.

# Usage


Example Usage Command:

    ./cvbs-decode -p -A --10cxadc3 composite-test.u16 composite-test

## Set Input Frequency 
 
`-f` Frequency Adjust in integers of hz, mhz, ghz or 4fsc/5fsc/8fsc/10fsc

`--cxadc` 28.6 MHz/8-bit (8fsc) Stock Crystal Native 8xFsc 8bit Unsigned Sampling Mode

`--cxadc3` 35.8 MHz/8-bit (10fsc) Stock Crystal Native 4xFsc 16bit Filtered Vertical Blanking Interval Data

`--10cxadc` 14.3 MHz/16-bit (4fsc) Stock Crystal 1.25x 8xFsc 8bit Unsigned Sampling Mode

`--10cxadc3` 17.9 MHz/16-bit (5fsc) Stock Crystal 1.25x 4xFsc 16bit Filtered Vertical Blanking Interval Data

## Set TV System

`-n` NTSC

`-p` PAL

## Decode Control

`-A` Automatic Sync Detection

`-S` Seek Frame of Capture

## Output in .TBC

The TBC format will store a lossless digital version of the entire baseband composite signal like a D2/D3 video tape. 

Full 4fsc 1135x625 PAL (17727262 hz) (25i) (4.2GB/min) (560mbps)

Full 4fsc 910x525 NTSC (14318181 hz) (29.97i) (3.4GB/min) (453mbps)

## CVBS Resolution Standards

720x576i PAL

720x480i NTSC

240p / 280p PAL/NTSC

900p CCTV (An non-standard use of the extra resolution area)