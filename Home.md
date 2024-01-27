![vhs-decode logo](https://github.com/oyvindln/vhs-decode/blob/vhs_decode/docs/vhs-decode_logo_256px.png)

# VHS-Decode Wiki 

This is the VHS-Decode Wiki written and maintained by [Harry Munday](https://github.com/harrypm) (harry@opcomedia.com),
Inside this wiki and its pages, you will find everything! from easy-to-understand technical guidance and notations for getting a signal out of VCRs, capturing original [FM RF](Signal-Sampling) signals off of tapes, storing them and finally processing them into lossless digital media archives.

VHS-Decode is part of a family of software sharing the same tools.

[CVBS (Composite) Decode](CVBS-Composite-Decode) / [HiFi Decode](HiFi-Decode) / [RTLSDR HiFi Decode](RTLSDR) / [LaserDisc Decode](https://github.com/happycube/ld-decode) / [CD-Decode](https://github.com/happycube/cd-decode) / [FL2K TBC Player](TBC-To-Analogue)

Don't know half the words used or things are? 

[Acronyms-Guide](https://github.com/oyvindln/vhs-decode/wiki/Acronyms-Guide) alongside the [The Frequently Asked Questions](FAQ) page will help.

## VHS-Decode Example Videos


We have a overview YouTube video!

<a href="http://www.youtube.com/watch?feature=player_embedded&v=Xb128g617sg" target="_blank">
 <img src="assets/images/video-thumbnails/decode-basic-video-thumbnail-1-2024.png" alt="Watch the video" width="500" height="" border="" />
</a>


Odysee [Offical VHS-Decode](https://odysee.com/@vhs-decode:7) - TheRealHarrypm

Odysee [The Rewinding](https://odysee.com/@therewinding:4) - MrCarter

YouTube [The Video Dump Channel](https://www.youtube.com/@videodumpchannel) - Jitterbug


## Concept of Software Decoding


*Bypass all non-essential hardware, and process it all in software directly.* 

*Capture today decode tomorrow!*

[Practically Any VCR/VTR](004-The-Tap-List#index) --> [FM RF Capture](RF-Capture-Guide) --> [Universal RF File of Video/HiFi Signals](File-&-Data-Formats)

-------

[RF File of Tape](File-&-Data-Formats) --> [FLAC Compression](RF-Compression-&-Decompression-Guide) --> [Optical Archive](Media-Archival-Guide) or [LTO Tape Archive](https://github.com/oyvindln/vhs-decode/wiki/Media-Archival-Guide#lto-linear-tape-open).

-------

RF File --> VHS-Decode --> Software Demodulation & Timebase Correction --> Composite/S-Video [.TBC Files](https://github.com/oyvindln/vhs-decode/wiki/File-&-Data-Formats) --> Chroma-Decoder -> Interlaced Video Files -> [Deinterlacing](Deinterlacing) -> Use on modern devices.

-------

RF File --> HiFi Decode --> Software Demodulation --> Noise Filtering --> Lossless 192khz 24-bit FLAC Audio --> Mux to video files.


## Summary


Thanks to low-cost analogue to digital converters [CX Cards](CX-Cards) & [RTLSDR](RTLSDR) alongside the [DomesDayDuplicator](https://github.com/harrypm/DomesdayDuplicator#readme) direct digitisation and archival of many magnetic analouge media formats can be done not only properly but affordably with original FM RF (Frequency Modualted Radio Frequency) signals being captured and preserved in the digital file realm.

Unlike baked-in standard S-Video/Composite and line-out HiFi audio capture, FM RF capture offers the full original tape signals making a true digital master copy of your analogue media removing the need for expensive time base correctors and even working physical players in the future.


## Benefits


RF capture and subsequent software decoding provides anyone with a standard desktop or laptop a complete software-defined videotape player with a full suite of "after the fact" broadcast level processing & manipulation tools with a full-frame software-based time base corrector, drop out detection, and compensation.

With basic use being a fluid copy-paste drag and drop experience [supporting multiple tape formats not just VHS](https://github.com/oyvindln/vhs-decode/wiki/Tape-Format-Support-List) and an extensive list of decoding options allowing for endless adjusting potential if required.

Unlike conventional methods software decoding provides not only the visual picture area but the entire signal frame including the vertical blanking area (VBI) so information such as [Closed Captions](NTSC-Closed-Captioning), [VITC Timecode](VITC-SMPTE-Timecode) and [Teletext](PAL-Teletext-Subtitles) can be visually inspected and digitally decoded automatically via `ld-process-vbi` to a standard `.JSON` metadata file or via 3rd party tools like [VHS-Teletext](https://github.com/ali1234/vhs-teletext/wiki).


## Composite & S-Video in a digital format! 


| TV System | Full-Frame 4fsc | Frequency      | Frame Rate | Field Rate | Data Rate CVBS      | Data Rate Y+C      | 
|-----------|-----------------|----------------|------------|------------|---------------------|--------------------| 
| PAL       | 1135x624        | 17727262 Hz    | 25i        | 50i        | 280mbps 2.1GB/min   | 560mbps 4.2GB/min  |
| NTSC      | 910x524         | 14318181 Hz    | 29.97i     | 59.94i     | 226.5mbps 1.7GB/min | 453mbps 3.4GB/min  |


Thanks to the [Time Base Corrected Format](https://github.com/oyvindln/vhs-decode/wiki/File-&-Data-Formats) ([Wikipedia Write-Up](https://en.wikipedia.org/wiki/Draft:.TBC_Time_Base_Corrected_Format)) 

The format is a fully open standard method of containing the full contents of a composite or Y/C separated video signal, this is similar to the 4fsc D2/D3 lossless SD broadcast tape formats but in a binary digital file format ready for software chroma decoding or playback via DACs.

The data is stored in the 16-bit `GREY16` format and Luminance (Y) files can be used with FFmpeg directly to render a greyscale full frame "open-matte" video, however the Chrominance (C) is QAM modulated hence "Digital S-Video" being a apt term.

[Also providing flexible export options for the image frame area.](https://github.com/oyvindln/vhs-decode/wiki/Command-List#example-usage-of-these-commands)

[LD-Analyse](https://github.com/oyvindln/vhs-decode/wiki/ld-analyse-User-Guide) (TBC Inspection Tool)

<img src="assets/images/Post-Processing/ld-analyse-chroma-frame-107-2023-02-23-23-01-21.png" width="600" height=""> 


## How it works


To see more expanded examples see the [The Visual Diagrams Page](https://github.com/oyvindln/vhs-decode/wiki/Diagram-Visuals).

<img src="assets/images/graphics/VHS-Decode-Continuous-New-2023-Consumer-Workflow-16-by-9.png" width="800" height="">

After FM RF capture analogue media can then be decoded to the Time Base Corrected format this uses [4fsc sampling](Signal-Sampling) in non-square pixels, this provides the full signal area, covering all possible information in the visible and non-visible areas, it also allows backwards support for playback to analogue systems as media see [Analogue Playback](TBC-To-Analouge) for more information.

Unlike conventional capture, Closed Captions, Teletext, VITC timecode, VITS test signals and more can all be recovered and even re-created digitally.

These TBC files can be played and inspected with `ld-analyse` (GNU radio too!), and easily 1 command encoded into standard colour or black & white video files in codec formats such as FFV1 for further use or direct archival.


## The Hardware Side  


This applies to both Video & HiFi FM RF

VCR/VTR Player --> FM Test Points --> Capacitor (0.1uf to 10uf) --> Cabling 50Ohm RG316/RG178 --> BNC or SMA Bulkhead --> "RF Tap" point mounted or snaked out the back of the device.

RF Tap --> RF Capture Hardware (CX Card or DdD) -> 8-bit or 16-bit RF Samples --> RF Data File --> Software Chain.

**Note** Sony's Video8 & Hi8 is only 1 RF signal point that contains Video/FM HiFI/RCTC-Timecode


## The Software Side


FM RF Data File -> FLAC Compression (this can be at the original capture rate or down-sampled)

For installation read the installation guides under the wiki tab.

Video FM File (RAW or FLAC) -> [VHS-Decode](RF-Capture-Decoding-Guide) ->  Demodulation & Time Base Correction -> `video.tbc` & `video_chroma.tbc` -> [VBI Data Extraction](https://github.com/oyvindln/vhs-decode/wiki/Identifying-vbi-data) `ld-process-vbi` -> `ld-analyse` Inspection & adjustment -> [Video Export](Video-Exporting-&-Gen-Chroma-Scripts) Video stream generation -> RGB/YUV Uncompressed Stream -> `tbc-video-export` FFmpeg Encode -> Final Interlaced Video File.

HiFi FM File (RAW or FLAC) -> [HiFi Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio) -> Demodulation & Noise Reduction -> FLAC 24-bit 192khz audio file (.flac / .wav)


## Video File Output


| Standard `760x488 NTSC` & `928x576 PAL` | Standard + VBI `760x528 NTSC` & `928x616 PAL`|
|-----------------------------------------|----------------------------------------------|
| <img src="assets/images/Post-Processing/TV-PC-Levels.png" width="400" height=""> | <img src="assets/images/Post-Processing/Jennings-With-VBI.png"  width="400" height=""> |
  
For viewing media we recommend players such as [Media Player Classic](https://www.codecguide.com/download_kl.htm) or [VLC](https://www.videolan.org/).

The decoded lossless TBC output is then run through the `chroma-decoder` (comb-filter in NTSC speak) which recovers the original colour and can output it as a `RGB` or `YUV` stream. 

Using this stream you can create a [interlaced](Deinterlacing) video file from your Composite or Y/C separated TBC files, and you have a few options for frame size which can be adjusted based on your media type such as media with VBI data, or letterbox cropped media.

`tbc-video-export` is the cross platform tool used to create a final starting video file via the Chroma-Decoder & FFmpeg. 

The default output is lossless compressed archival ready `FFV1` & `FLAC` video and audio streams in the reliable `.mkv` (Matroska) container, but many [FFmpeg Profiles](https://github.com/oyvindln/vhs-decode/wiki/TBC-to-Video-Export-Guide#ffmpeg-profiles) are available from ProRes HQ to 8mbps De-Interlaced Odysee ready files and its easy to add your own via the tbc-video-export.json file at any time.


## Software Post Processing


- [Lossless Cut](https://github.com/mifi/lossless-cut) & [DaVinci Resolve](https://www.blackmagicdesign.com/nz/products/davinciresolve/) are recommended For editing.

- [Interlacing & Deinterlacing Guide](Deinterlacing)

After the interlaced video files are created they can then be de-interlaced quickly with [bwdif](https://ffmpeg.org/ffmpeg-filters.html#toc-bwdif) but today with deinterlacers like [QTGMC](http://avisynth.nl/index.php/QTGMC) can be easily used inside of [StaxRip](https://github.com/staxrip/staxrip/releases/) with a few clicks providing a very high-quality motion accurate progressive video files.


# Current State & Development


VHS-Decode supports decoding both stable and especially unstable media incredibly well with added support for SMPTE-C/Umatic SP/EIAJ/Philips VCR - 2023

VHS-Decode has support added for Video8, Hi8 - 2022

VHS-Decode beats out Panasonics & JVC's prosumer and professional internal TBC cards such as the ones found inside the NV-HS950B, AG-1980P, AG-7650, and well-known external TBCs like the Data Video TBC-1000/TBC-3000 and the FORA FA-310P - 2021


## Features

* Cross Platform Support
* Software Time Base Correction 
* Full Post Signal Decoding Control
* Advanced dropout detection and concealment
* Advanced VBI Data Reader (Metadata Extraction)
* Backwards Support to analogue systems.
* Wide scope of tape formats supported.
* Easy profile based video file exporting.


## Limitations


Your VCR needs to be mechanically stable and able to track the tape this means decks that are dramatically out of spec will have to be adjusted that's about it, standard capture rules of thumb such as tracking adjustment per tape/segment with channel up/down buttons/sliders or knobs on pro decks and keeping the heads/guides clean still applies.


## Future Ideas & Plans


In the future, It would be ideal to capture all head drum signals with a custom amp/capture board and then do tracking in software, but for now, refining an already tried and working test point path based capture and increasing format support is the clear priority alongside increasing the processing speed, and building on standardised workflows.