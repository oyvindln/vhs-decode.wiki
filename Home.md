![vhs-decode logo](https://github.com/oyvindln/vhs-decode/blob/vhs_decode/docs/VHS-Decode-Logo/vhs-decode_logo_256px.png)

# Summary

This is the VHS-Decode Wiki maintained primarily by [harrypm](https://github.com/harrypm) (harry@opcomedia.com),
Inside this wiki and its pages, you will find easy-to-understand technical guidance and notations for getting a signal out of VCRs, capturing original modulated RF signals off of tapes, and processing them into video.

Thanks to the developmental crossover [Composite (CVBS) Decode](CVBS-Composite-Decode) exists.

[HiFi](https://github.com/oyvindln/vhs-decode/wiki/003-Audio#hifi-decode-hifi-rf-into-audio-installation-and-usage), [LaserDisc](https://github.com/happycube/ld-decode) and [CD Decode](https://github.com/happycube/cd-decode) are also a thing!

## Concept of VHS-Decode

*Bypass all non-essential hardware, and process it all in software directly.*

Thanks to CXADC and the DomesDay Duplicator direct digitisation allows for an affordable and simple way to create a true 1:1 archival copy of analogue tape mediums allowing, via VHS-Decode for complete "after the fact" broadcast level processing & manipulation with a full-frame software-based time base corrector, allowing down to RF Sample level of correction control.

Since the process involves the original modulated tape signal being captured & saved to file before decoding, your tape can be preserved today with all its original contents, from visual to vertical blanking area (VBI) information like subtitles and timecode and as this project evolves eventually it will be able to decode practically all analogue tape formats, you just have to capture it!

# [The TBC Format](https://github.com/oyvindln/vhs-decode/wiki/File-&-Data-Formats)

Originally developed for LD-Decode, the .tbc format contains the full-time base corrected [4fsc](Signal-Sampling) video signal in the digital component space using standard 16-bit unsigned greyscale values, however, the chroma (colour data) and luma (B/W image data) are separated for tape decoding to allow more post decoding control with the gen chroma scripts that interact with the chroma decoder to combine the 2 said TBC files can be combined in real-time.

These TBC files can be played and inspected with ld-analyse (GNU radio too!), and easily 1 command encoded into standard colour or black & white video files in codec formats such as FFV1 for further use or direct archival.

Since the media is decoded to the [4fsc composite standard](Signal-Sampling) in square pixels, providing full resolving potential of the tape in the composite or S-Video domain one could say, including the normally non-visible vertical blanking area (VBI) is fully available for post use.

Frame Size & Frequency is the following:

1135x625 For PAL (17727262 Hz) (25i) (560mbps) (4.2GB/min) 

910x525 For NTSC (14318181 Hz) (29.97i) (453mbps) (3.4GB/min)

# Current capture chains today look like the following:

## [The Hardware Chain](004-The-Tap-List)

VCR/VTR Device -> Video/HiFi RAW RF Test Points -> Normally a 10uf Capacitor -> 50Ohm RG316 BNC or SMA cable -> RF Capture Hardware (CX Card or DdD) -> 8-bit or 16-bit RF Samples -> RF Data File -> Software Chain.

## [The Software Chain](https://github.com/oyvindln/vhs-decode#readme)

Video RF Data File -> FLAC Compression (Archive) -> Demodulation & Time Base Correction -> TBC File -> Dropout Correction -> Metadata Export -> Video Generation -> 10-bit 4:2:2 FFV1 [.MKV](https://www.matroska.org/what_is_matroska.html) 70~100mbps [interlaced](https://en.wikipedia.org/wiki/Interlaced_video) digital video file 928x576 For PAL (25i) and 760x488 For NTSC (29.97i)

This file can then be de-interlaced with [bwdif](https://ffmpeg.org/ffmpeg-filters.html#toc-bwdif), [w3fdif](https://ffmpeg.org/ffmpeg-filters.html#toc-w3fdif) but most use [QTGMC](http://avisynth.nl/index.php/QTGMC) via Avisynth which can be done inside of [StaxRip](https://github.com/staxrip/staxrip/releases/) with a few clicks. 

Audio HiFi RF Data File -> [FLAC Compression](https://en.wikipedia.org/wiki/FLAC) (Archive) -> [HiFi Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio) -> Demodulation & Noise Reduction -> FLAC or PCM 24-bit 192khz audio file (.flac / .wav)

HiFi Audio tapes without a duel capture solution i.e 2 CX Cards one might want to run it twice, but for stable HiFi Media capturing the baseband RCA outputs on the back with current-gen audio capture equipment is fairly acceptable as one should always try to have a reference capture if possible for A/V alignment and error checking and is of course required for Linear only audio media. (Video8/High8 have a combined signal)

## [Current State & Future](Current-Development-State)

This project currently has one hard limitation, your VCR needs to be mechanically stable somewhat and able to track the tape this means decks that are out of spec will have to be adjusted that's about it tracking should be adjusted per segment with channel up/down or knobs on pro decks.

For both stable and especially unstable media, decode beats out Panasonics prosumer and professional internal TBC cards such as the ones found inside the NV-HS950B, AG-1980P, AG-7650, and external TBCs like the Data Video TBC-1000/TBC-3000 and the FORA FA-310P. 

In the future, It would be ideal to capture all head drum signals with a custom amp/capture board and then do tracking in software, but for now, refining an already tried and working system and increasing format support is the clear priority alongside increasing the processing speed.
