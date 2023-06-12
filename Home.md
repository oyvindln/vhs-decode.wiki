![vhs-decode logo](https://github.com/oyvindln/vhs-decode/blob/vhs_decode/docs/vhs-decode_logo_256px.png)

# VHS-Decode Wiki 

This is the VHS-Decode Wiki written and maintained by [Harry Munday](https://github.com/harrypm) (harry@opcomedia.com),
Inside this wiki and its pages, you will find everything! from easy-to-understand technical guidance and notations for getting a signal out of VCRs, capturing original [FM RF](Signal-Sampling.md) signals off of tapes and finally processing them into lossless digital media archives.

VHS-Decode is part of a family of software decoders sharing the same tools.

[CVBS (Composite) Decode](CVBS-Composite-Decode) / [HiFi Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio#hifi-decode-hifi-rf-into-audio-installation-and-usage) / [LaserDisc Decode](https://github.com/happycube/ld-decode) / [CD-Decode](https://github.com/happycube/cd-decode)
## Concept of VHS-Decode

*Bypass all non-essential hardware, and process it all in software directly.* 

*Capture today decode tomorrow!*

Practically Any VCR --> [FM RF](Signal-Sampling) Capture --> RF File of Tape's FM Signal -> Software Demouldation & Timebase Correction --> Lossless TBC Files --> Video Files

## Summary

Thanks to low-cost CX Cards alongside the DomesDayDuplicator today digitisation and archival of tapes can be done not only properly but affordably with tapes' original FM (Frequency Modulated) signals being captured and preserved for software decoding and digital archival.

Unlike baked-in standard S-Video/Composite and line-out audio capture, FM RF capture offers the full original tape signals making a true digital master copy of your analogue media removing the need for expensive time base correctors and even working physical players in the future.

Software tape decoding provides anyone with a standard desktop or laptop a complete software-defined videotape player with a full suite of "after the fact" broadcast level processing & manipulation tools with a full-frame software-based time base corrector, and an extensive list of decoding options allowing for a hands-off copy-paste experience or endless tinkering if desired.

Unlike consumer or prosumer methods software decoding provides not only the visual picture area but the entire signal including the vertical blanking area (VBI) so information such as [Closed Captions](Closed-Captioning), [VITC Timecode](VITC-SMPTE-Timecode) and [Teletext](Teletext) can be visually inspected and digitally traslated manually by any 3rd party tools or automatically via `ld-process-vbi`.

## Order Of Documentation

In order to correctly understand this project you will need practical information for setup/usage and a little theory helps for correct handling, its generally no more than 1-2 hours of reading, 

If you know what you are looking for on the right-hand side, the dropdown tab of indexed pages will help you.

[Acronyms-Guide](https://github.com/oyvindln/vhs-decode/wiki/Acronyms-Guide) Dont know half the words used? Read this doc first!

[The Readme](https://github.com/oyvindln/vhs-decode#readme) The term RTFM does apply here as the readme has practical operation installation information.

[The FAQ](FAQ) Frequently Asked Questions, this breaks down almost every segment of the project and should be read through no matter what you know.

[The Visual Diagrams Page](https://github.com/oyvindln/vhs-decode/wiki/Diagram-Visuals) There have been many documented workflows and processing chains at an overview level this is useful to reference if any part confuses you or you want an idea of how to build a workflow.

[The Tap List](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List) & [VCR Reports](https://github.com/oyvindln/vhs-decode/wiki/VCR-reports) has a range of notes and high-resolution Consumer/Prosumer/Professional VCR's of different tape formats that have been modified for daily RF capture usage.

## How it works

After FM RF capture analogue media can then be decoded to the Time Base Corrected format this uses [4fsc sampling](Signal-Sampling) in square pixels, this provides the full signal area, covering all possible information in the visible and non-visible areas, it also allows backwards support for playback to analogue systems as media see [Analouge Playback](TBC-To-Analouge) for more information.

Unlike conventional capture, Closed Captions, Teletext, VITC timecode, VITS test signals and more can all be recovered and even re-created digitally.

These TBC files can be played and inspected with `ld-analyse` (GNU radio too!), and easily 1 command encoded into standard colour or black & white video files in codec formats such as FFV1 for further use or direct archival.

## [The Time Base Corrected Format](https://github.com/oyvindln/vhs-decode/wiki/File-&-Data-Formats)

[Wikipedia Write-Up](https://en.wikipedia.org/wiki/Draft:.TBC_Time_Base_Corrected_Format)

The TBC format is a fully open standard containing the full contents of a composite video signal, this is similar to D2/D3 broadcast tape formats but in a digital file format instead of on linear tape.

The data is stored in the 16-bit `GREY16` format and Luminance (Y) files can be used with FFmpeg directly.

1135x625 For PAL (17727262 Hz) (25i) (560mbps) (4.2GB/min) (252GB/hour)

910x525 For NTSC (14318181 Hz) (29.97i) (453mbps) (3.4GB/min) (204GB/hour)

## The Hardware Side  

This applies to both Video & HiFi FM RF

VCR/VTR Player --> FM Test Points --> Capacitor (0.1uf to 10uf) --> Cabling 50Ohm RG316/RG178 --> BNC or SMA Bulkhead --> "RF Tap" point mounted or snaked out the back of the device.

RF Tap --> RF Capture Hardware (CX Card or DdD) -> 8-bit or 16-bit RF Samples --> RF Data File --> Software Chain.

**Note** Sony's Video8 & High8 is only 1 RF signal point that contains Video/FM HiFI/RCTC-Timecode

## The Software Side

### Compression for Archive 

Video RF Data File -> FLAC Compression (this can be at the original capture rate or re-sampled)
### Decoding 

Video FM File (FLAC or RAW) -> [VHS-Decode](https://github.com/oyvindln/vhs-decode#readme) ->  Demodulation & Time Base Correction -> `video.tbc` & `video_chroma.tbc` -> VBI-Data Extraction -> `ld-analyse` Inspection & adjustment -> Standard Video Genaration

HiFi FM File (FLAC or RAW) -> [HiFi Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio) -> Demodulation & Noise Reduction -> FLAC 24-bit 192khz audio file (.flac / .wav)

HiFi Audio tapes without a duel capture solution i.e 2 CX Cards or a DdD/CX Combo will require 2 runs, but for stable HiFi, media capturing the baseband line outputs on the back of your unit with current-gen audio capture equipment is fairly acceptable.

## Video File Output Resolutions

After decoding you can create a video with your 2 TBC files this will be always [interlaced](https://en.wikipedia.org/wiki/Interlaced_video) you have a few options for frame size and resolution which can be adjusted based on your media type 

## Full-Frame

1135x624 PAL

910x524 NTSC

#### Active Image Area (Default)

928x576 PAL SD

760x488 NTSC SD

##### Full Vertical (VBI Area)

928x624 PAL SD

760x528 NTSC SD

## Video Codec Options

After decoding you can encode to anything FFmpeg supports below is 4 standard codecs to pick for example.

* Lossless Compressed FFV1 10-bit 4:2:2 in .mkv 70~100mbps. - Archival & Playback.

* Uncompressed V210 10-bit 4:2:2 in .mov 290mbps - Universal Editing & Mastering*

* Visually Lossless ProRes HQ 10-bit 4:2:2 in .mov 70mbps Editing & Playback.*

* Visually Lossless ProRes 4444XQ 10-bit 4:4:4 in .mov 130mbps Universal Editing & Mastering.*

(* Currently via manual script change only, this update is being worked on)

## Software Deinterlacing 

(Note a full post-production guide is in the works)

After the interlaced video files are created they can then be de-interlaced quickly with [bwdif](https://ffmpeg.org/ffmpeg-filters.html#toc-bwdif) but today with deinterlacers like [QTGMC](http://avisynth.nl/index.php/QTGMC) can be easily used inside of [StaxRip](https://github.com/staxrip/staxrip/releases/) with a few clicks providing a very high-quality motion accurate progressive video file.

# Current State & Development

VHS-Decode beats out Panasonics & JVC's prosumer and professional internal TBC cards such as the ones found inside the NV-HS950B, AG-1980P, AG-7650, and well-known external TBCs like the Data Video TBC-1000/TBC-3000 and the FORA FA-310P.

VHS-Decode supports decoding both stable and especially unstable media incredibly well.

## Features 

* Software Time Base Correction 
* Full RF decoding control 
* Metadata Extraction (VBI Data)

## Limitations
  
Your VCR needs to be mechanically stable and able to track the tape this means decks that are dramatically out of spec will have to be adjusted that's about it, standard capture rules of thumb such as tracking adjustment per tape/segment with channel up/down buttons/sliders or knobs on pro decks and keeping the heads/guides clean still applies, TLDR; if the deck plays it you can capture it.

## Future Ideas & Plans

In the future, It would be ideal to capture all head drum signals with a custom amp/capture board and then do tracking in software, but for now, refining an already tried and working software-based system and increasing format support is the clear priority alongside increasing the processing speed, and building on standardised workflows.
