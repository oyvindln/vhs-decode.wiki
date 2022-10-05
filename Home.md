![vhs-decode logo](https://github.com/oyvindln/vhs-decode/blob/vhs_decode/docs/vhs-decode_logo_256px.png)

# Summary

This is the VHS-Decode Wiki maintained primarily by [harrypm](https://github.com/harrypm) (harry@opcomedia.com),
Inside this wiki and its pages, you will find easy to understand technical guidance and notations for getting a signal out of VCRs, capturing original modulated RF signals off of tapes, and processing them into video.

Thanks to the developmental crossover [Composite (CVBS) Decode](CVBS-Composite-Decode) exists.

[HiFi](https://github.com/oyvindln/vhs-decode/wiki/003-Audio#hifi-decode-hifi-rf-into-audio-installation-and-usage), [LaserDisk](https://github.com/happycube/ld-decode) and [CD Decode](https://github.com/happycube/cd-decode) are also a thing!

## Concept of VHS-Decode

*Bypass all non-essential hardware, process it all in software directly.*

Thanks to CXADC and the DomesDay Duplicator simple direct digitisation allows for an affordable and simple way to create a true 1:1 copy of analogue tape mediums allowing, via VHS-Decode for complete "after the fact" broadcast level processing & manipulation with a full-frame software-based time base corrector, allowing down to RF Sample level of correction control.

Since the process involves original modulated tape signal being captured & saved to file before decoding, your tape can be preserved today with all its original contents, from visual to vertical blanking area (VBI) information like subtitles and timecode and as this project evolves eventually it will be able to decode practically all analogue tape formats, you just have to capture it!

# [The TBC Format](File-&-Data-Formats#the-tbc-format)

Originally developed for LD-Decode the .tbc format contains the full time base corrected 4fsc (4x the sampling of source RF signal basically) video signal in the digital component space (In 16-bit greyscale values) chroma and luma are separated for tape decoding to allow more post decoding control with the gen chroma scripts that interact with the chroma decoder to combine the 2 said TBC files.

These TBC files can be played and inspected with ld-analyse (GNU radio too!), and easily 1 command encoded into standard colour or black & white video files in codec formats such as FFV1 for further use or direct archival.

Since the media is decoded to the [4fsc composite standard](Signal-Sampling) in square pixels, providing full resolving potential of the tape in the composite or S-Video domain one could say, including the normally non-visible vertical blanking area (VBI) is fully available for post use.

Frame Size & Frequency is the following:

1135x625 For PAL (17727262 hz) (25i)

910x525 For NTSC (14318181 hz) (30i)

# Current capture chains today look like the following:

## [The Hardware Chain](004-The-Tap-List)

VCR/VTR Device -> Video/HiFi RAW RF Test Points -> Possibly an 10-100uf Capacitor -> 50Ohm RG316 BNC or SMA cable -> RF Capture Hardware (CX Card or DdD) -> 8-bit or 16-bit RF Samples -> RF Data File -> Software Chain.

## [The Software Chain](https://github.com/oyvindln/vhs-decode#readme)

Video RF Data File -> FLAC Compression (Archive) -> Demodulation & Time Base Correction -> TBC File -> Dropout Correction -> Metadata Export -> Video Generation -> 10-bit 4:2:2 FFV1 80~100mbps interlaced digital video file 928x576 For PAL (25i) 928x480 For NTSC (30i)

This file can then be de-interlaced with [bwdif](https://ffmpeg.org/ffmpeg-filters.html#toc-bwdif), [w3fdif](https://ffmpeg.org/ffmpeg-filters.html#toc-w3fdif) but most use [QTGMC](http://avisynth.nl/index.php/QTGMC) via Avisynth witch can be done inside of [StaxRip](https://github.com/staxrip/staxrip/releases/) with a few clicks. 

Audio HiFi RF Data File -> FLAC Compression (Archive) -> [HiFi Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio) -> Demodulation & Noise Reduction -> FLAC or PCM 24-bit 192khz audio file (.flac / .wav)

HiFi Audio tapes without an duel capture solution i.e 2 CX Cards one might want to run it twice, but for stable HiFi Media capturing the baseband RCA outputs on the back with current gen audio capture equipment is fairly acceptable as one should always try to have a reference capture if possible for A/V alignment and error checking and of course linear non HiFi audio media.

## [Current State & Future](Current-Development-State)

This project currently relies on signal tracking chips on VCRs that tracks the signal correctly before demodulation, however for well-tracked and stable media tapes, decode far surpasses prosumer level VCR decks Time Base Correction boards such as an Panasonic AG-1980P/NV-HS950 (S)VHS Decks beating the TBC-3000 and FA-310P in terms of error handling and offers beyond commercial grade equipment in terms of levels of precise control for demodulation and time base correction witch can be hands off operation "copy paste run" or tweaked on a per tape/capture basis.

In the future, It would be ideal to capture all head drum signals with a custom amp/capture board and then do tracking in software, but for now, refining an already tried and working system and increasing format support is the clear priority alongside increasing the processing speed.
