<img src="assets/images/graphics/Cross-Platform-VHS-Decode-Trasparent.png" width="300" height="">


# VHS-Decode Wiki 


This is the VHS-Decode Wiki written and maintained by [Harry Munday](https://github.com/harrypm) (harry@opcomedia.com)
Inside this wiki and its pages, you will find everything! From easy-to-understand technical guidance and notations for getting a signal out of VCRs, capturing original [FM RF](Signal-Sampling) signals off of tapes, storing them and finally processing them into lossless digital media archives.

VHS-Decode is part of a family of software sharing the same tools & developers!

[CVBS (Composite) Decode](CVBS-Composite-Decode) / [HiFi Decode](HiFi-Decode) / [RTLSDR HiFi Decode](RTLSDR) / [LaserDisc Decode](https://github.com/happycube/ld-decode) / [MUSE-Decode](https://bitbucket.org/staffanulfberg/ldaudio/src/master/musecpp/) / [CD-Decode](https://github.com/happycube/cd-decode) / [FL2K TBC Player](TBC-To-Analogue)


## Start Here!


- [Workflow Guide](Workflow-Guide)
- [The Frequently Asked Questions](FAQ)
- [Discord Community](https://discord.gg/pVVrrxd)

Visit [Donations](https://github.com/oyvindln/vhs-decode/wiki/Donations) if you want to support the work!


## Features of Decodes


- Full Signal Software Time Base Correction "TBC"
- Cross Platform Support
- Full Post Signal Decoding Control (FM Demod to Comb Filtering)
- Advanced dropout detection and concealment
- Advanced VBI Data Reader & Metadata Extraction
- Backwards Support to analogue systems
- Wide Range of Tape Formats Supported
- Easy profile based video file exporting


## VHS-Decode Example Videos


We have an introduction [YouTube](https://www.youtube.com/watch?v=Xb128g617sg) / [Odyesee](https://odysee.com/@vhs-decode:7/vhs-decode-basic-overview-2024:b) video!

<a href="http://www.youtube.com/watch?feature=player_embedded&v=Xb128g617sg" target="_blank">
 <img src="assets/images/video-thumbnails/decode-basic-video-thumbnail-1-2024.png" alt="Watch the video" width="400" height="" border="" />
</a>

And more content: 

Odysee [Official VHS-Decode](https://odysee.com/@vhs-decode:7) - `therealharrypm`

Odysee [The Rewinding](https://odysee.com/@therewinding:4) - `MrCarter`

YouTube [The Video Dump Channel](https://www.youtube.com/@videodumpchannel) - `Jitterbug`


## Summary


Thanks to a [flexible range](Workflow-Guide) of low-cost analogue to digital converter options direct digitisation and archival of many magnetic analogue media formats can be done not only properly, but affordably with [original FM RF](Signal-Sampling) (Frequency Modulated Radio Frequency) signals being captured and preserved in the digital file realm in generic PCM samples.

This is dubbed as the "FM RF Archival" method. 

Unlike limited baked-in standard S-Video/Composite, or "baseband" video & audio capture, FM RF capture allows the original tape signals to be stored making a true digital master copy of your analogue media, thus removing the need for expensive time base corrector or even working physical players in the future.

The decode family of tools brings you a state of the art archival toolchain to make use of these FM RF archives today!


## Benefits


- Simpler digitisation.

Rather than a wide range of different video capture equipment with highly variable quality factors (visual results) the hardware for the actual "capture" side of things is much more generic in complexity, due to being direct ADC's making generic PCM sample data, with most setups now capturing directly to lossless compressed FLAC, just like audio capture, but with some extra zeros of bandwith.

- Near endless remastering potential. 

With the conversion from raw data to baseband, then to digital video being a fluid copy-paste drag 'n drop experience in the software domain for [many tape formats](https://github.com/oyvindln/vhs-decode/wiki/Tape-Format-Support-List) not limited to just VHS or SVHS, the burden of effort for professional archives is no longer tied to high cost real-time equipment, just working well enough machines that can read the FM off tapes.

You are only limited to the potential of the media format instead of just some capture card or codec used to transfer it! 

- Open-Source Workflow.

Anyone with a standard desktop or laptop from the last 15 years can use the decode suite, it's cross-platform and entirely open-source, freely providing a full suite of "after the fact" broadcast level processing & manipulation tools with a full-frame software-based time base corrector, drop out detection & compensation, anyone can expand the features or port it to new platforms. 


## Breakdown of FM RF Archival


*Bypass all non-essential hardware, and process it all in software directly.* 

*Capture today, decode tomorrow!*

<img src="assets/images/graphics/VHS-Decode-Workflow-16-by-9-Overview-Current.png" width="800" height="">

To see more expanded examples, see [The Visual Diagrams Page](Diagram-Visuals).

> [!NOTE]
> Sony's 8mm formats Video8 & Hi8 is only 1 RF signal point that contains Video/HiFI FM/RCTC-Timecode, but VHS & Betamax are two separate FM RF test points. 


## Capture & Decode Workflow


For various tape media formats we create what we call an "RF Tap" and it's as simple as the following: (2020-2022 workflow)

- VCR/VTR Player --> Find RF Tap test point or direct RF output pins pre-amplifyer IC's --> Add a Decoupling 10 µF Ceramic Capacitor --> 50/75 Ohm RG316/RG178 Cabling --> BNC Bulkhead Connector. 

The more optimised workflow employs a high impedance amplifier between the Video/HiFi tap and your capture devices: (2023-Current)

- Find RF Tap test point or direct RF output pins pre-amplifyer IC's --> 50/75 Ohm RG316/RG178 Cabling --> [ADA4857 Amplifier](Amplifier-Setup-Guide) 50/75 Ohm RG316/RG178 Cabling --> BNC Bulkhead Connector.

RF Capture Hardware (CX Card, CX Cards Clockgen Mod, DdD, MIRSC, or any ADC platforms that can provide PCM sampling will work)

- Real-Time FLAC compression --> 8/10/12/16-bit RF PCM style file --> Software Decoding (since Feb 2025 FLAC v1.5.0 update)

-----

1. [Practically Any VCR/VTR/Camcorder](004-The-Tap-List#index) --> [Analog to Digital Converter "ADC" 28-40msps](Workflow-Guide) --> [Generic RF File of Video/HiFi Signals](File-&-Data-Formats).

2. [FLAC Compressed RF Capture](RF-Compression-&-Decompression-Guide) --> [Optical Archive](Media-Archival-Guide) or [LTO Tape Archive](Media-Archival-Guide#lto-linear-tape-open).

3.  HiFi FM File (RAW or FLAC) --> [HiFi Decode](HiFi-Decode) --> Demodulation & Noise Reduction --> FLAC/PCM 48kHz 24-bit audio file.

4.  Video FM File (RAW or FLAC) --> [VHS-Decode](RF-Capture-Decoding-Guide) -->  Demodulation & Time Base Correction --> Composite or S-Video [.TBC Files](File-&-Data-Formats) `video.tbc` & `video_chroma.tbc` --> [VBI Data Extraction](Identifying-vbi-data) via `ld-process-vbi` (Closed Captions / VITC etc) --> Updated JSON file.

5.  `ld-analyse` Framing/Levels adjustment & inspection --> [Video Export](TBC-to-Video-Export-Guide) (FFmpeg & Chroma-Decoder) --> Comb Filtering & YUV Encoding --> Final Interlaced FFV1 10-bit 4:2:2 Video File.

6.  Interlaced Video Files --> [Deinterlacing](Deinterlacing) --> Use on modern devices.


# Full 4fsc Composite & S-Video in a digital format! 


Unlike conventional methods, software decoding provides [4fsc sampling](Signal-Sampling) in non-square pixels so not only the visual picture area but the entire signal frame including the vertical blanking area (VBI) so information such as [Closed Captions](Closed-Captioning), [VITC Timecode](VITC-SMPTE-Timecode) and [Teletext](Teletext) can be visually inspected and some can be digitally decoded automatically via `ld-process-vbi` to a standard `.JSON` [metadata file](JSON-Metadata-format) or via 3rd party tools like [VHS-Teletext](https://github.com/ali1234/vhs-teletext/wiki).

<img src="assets/images/example-media/Full-Frame-Exports/DdD-EBU-Colour-Bar-PAL-VHS-SP-Full-Frame-Colour.png" width="600" height=""> 


Thanks to the [Time Base Corrected Format:](File-&-Data-Formats)


| TV System | Full-Frame 4fsc | Frequency      | Frame Rate | Field Rate | Data Rate CVBS      | Data Rate Y+C      | 
|-----------|-----------------|----------------|------------|------------|---------------------|--------------------| 
| PAL       | 1135x624        | 17727262 Hz    | 25i        | 50i        | 280mbps 2.1GB/min   | 560mbps 4.2GB/min  |
| NTSC      | 910x524         | 14318181 Hz    | 29.97i     | 59.94i     | 226.5mbps 1.7GB/min | 453mbps 3.4GB/min  |


The `.tbc` format is a fully open standard method of containing the full 4fsc sampled contents of a composite or Y/C separated video signal, this is similar to the 4fsc D2/D3 lossless SD broadcast tape formats but in a binary digital file format ready for software chroma decoding or playback back to analogue systems via DACs.

The data is stored in the 16-bit `GREY16` format and Luminance (Y) files can be used with FFmpeg directly to render a greyscale full frame "open-matte" video, however the Chrominance (C) is QAM modulated hence "Digital S-Video" being a apt term.

This baseband signal file or file set can also be opened in GNUradio it also allows backwards support for playback to analogue systems as media see [Analogue Playback](TBC-To-Analouge) for more information.


# Post Inspection & Levels Adjustment


Thanks to the ld-tools suite but critically [ld-analyse](https://github.com/oyvindln/vhs-decode/wiki/ld-analyse-User-Guide) (TBC Inspection Tool), complete software control & adjustment over decoded 4fsc Composite/S-Video is visually possible in the baseband signal domain, before final YUV conversion to video files, replacing legacy scopes and limitations of hardware chroma decoding.

- Adjustable Black & White levels
- Adjustable Active Picture Area Selection
- 1D/2D/3D NTSC and PAL Transform 2D & Transform 3D Chroma-Decoders (Comb-Filter)
- Line Scope Adjustment
- Vectorscope Adjustment

<img src="assets/tbc-tools/v3.x.x/analyse-vhs-decode-svhs-&-scopes.png" width="900" height="">


# Video File Output


After decoding and inspection/adjustment, the `.tbc` files can then run through the `chroma-decoder` (comb-filter in NTSC speak) which recovers the original colour and can output it as a `RGB` or `YUV` stream merged with the Luma B/W information, however this task today is virtually hands-off with `tbc-video-export`.

For viewing media we recommend players such as [Media Player Classic](https://www.codecguide.com/download_kl.htm) or [VLC](https://www.videolan.org/).


| Standard `720x486 NTSC` & `720x576 PAL` | Standard + VBI `720x512 NTSC` & `720x608 PAL`|
|-----------------------------------------|----------------------------------------------|
| <img src="assets/images/Post-Processing/TV-PC-Levels.png" width="400" height=""> | <img src="assets/images/Post-Processing/Jennings-With-VBI.png"  width="400" height=""> |

The default output is lossless compressed archival standard [interlaced](Deinterlacing) 10-bit 4:2:2 `FFV1` video & `FLAC` audio in the reliable `.mkv` (Matroska) container, but many [FFmpeg Profiles](https://github.com/oyvindln/vhs-decode/wiki/TBC-to-Video-Export-Guide#ffmpeg-profiles) are available for legacy compatibility including V210, IMX50 & ProRes HQ. 


## Software Post Processing


- [Lossless Cut](https://github.com/mifi/lossless-cut) & [DaVinci Resolve](https://www.blackmagicdesign.com/nz/products/davinciresolve/) are recommended for editing.

- [Interlacing & Deinterlacing Guide](Deinterlacing)

After initial interlaced video files are created, it can then be be de-interlaced quickly with [bwdif](https://ffmpeg.org/ffmpeg-filters.html#toc-bwdif). However, today more powerful deinterlacers like [QTGMC](http://avisynth.nl/index.php/QTGMC) can be easily used inside of [StaxRip](https://github.com/staxrip/staxrip/releases/) or [Hybrid](https://www.selur.de/downloads) with a few clicks, providing a very high-quality motion accurate progressive video files, ready for modern progressive system only use.


# Current State & Development Notes


- Stable MacOS Support, GUI lanuncher, video export, audio alignment and adjustment carry over fully integrated into tbc-tools alongside the nnTrasfrom3D NTSC comb filter - April 2026

- Real-time FLAC compressed FM RF Archival on most hardware due to FLAC v1.5.0 - Feb 2025

- Decode now supports 2" Quaduplex 819-line and 405-line, and SECAM colour decoding is established - 2025

- HiFi-Decode now is equal if not greater than last generation decks for HiFi FM decoding - 2025

- Decode has self-contained cross-platform support, and has standardised multichannel RF capture workflows - 2023

- Decode supports decoding both stable and especially unstable media incredibly well with added support for SMPTE-C/Umatic SP/EIAJ/Philips VCR - 2023

- Decode has support added for Video8, Hi8 - 2022

- Decode surpasses in-deck time base corrector hardware & rivals dedicated commercial units - 2021


## Limitations


FM RF capture and post software decoding just cuts out the signal handling, not the physical handling.

Your VCR needs to be mechanically functional and able to track the tape. This means decks that are dramatically out of spec will have to be serviced/adjusted.

Standard capture rules of thumb such as tracking adjustment per tape/segment with channel up/down buttons/sliders or knobs on pro decks and keeping the heads/guides clean still applies, as with any tape media playback as long as the heads read the signal RF capture will get the most direct capture of it.


## Future Ideas & Plans


In the future, It would be ideal to capture all head drum signals with a custom amp/capture board and then do tracking in software, but for now, refining an already tried and working test point path based capture and increasing format support is the clear priority alongside increasing the processing speed, and building on [standardised workflows](Workflow-Guide).