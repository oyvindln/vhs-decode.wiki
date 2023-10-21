# Archive Standards Doc 


This doc is for presentation of preservation standards for public archives.

## Notes on using The Internet Archive

[Editing Proxy or Derivatives](https://archive.org/help/derivatives.php)

# IA Standard #001 


Internet Archive Upload Standard #001 - Analogue Tape Media


## Example 


https://archive.org/details/vhs-decode-munday-demo-tape-2022


## Time and Date 


YYYY.MM.DD or DD.MM.YYYY

HH.MM.SS - Universal


## Folder Structure


Tape Name  
     
     Notes.txt
     RF Data    --> .LDF / .u8 / .u16 / .flac
     Software   --> LD-Tools / VHS-Decode - Windows
     TBC Files  --> TBC Data / LOG / JSON
     Video Data --> FFV1 / FLAC / .mkv 
     Audio Data --> FLAC / .flac or .mka


## RF Technical 


Native sample rate should be correctly stated an flac compressed.

If re-sampled it should be stated size of original and or if possible upload original too.


## Video Technical: 


Codec:     `FFV1`

Croma-Subsampling: `4:2:2` 

Bit Depth: `10-bit` or `8-bit`

Container: `MKV`


## Audio Technical: 

Codec: `PCM` or `FLAC`

Bit Depth: `16-bit Integer` / `24-bit Integer` / `32-bit Float`

Rate: `48khz` / `192khz`

Container: `.flac` or `.mka`


## Proxy Media


HEVC 25mbps 4:2:0 10-bit in `.mov` QuickTime container.

AVC 28mbps 4:2:0 8-bit in `m2ts` Blu-Ray compliant container.

If de-interlacing such as QTGMC, BWDIF or IVTC is used it should be stated and original interlaced versions should always be included to meet full-set standards.

Resolution can be conformed to 

`720x480 NTSC` / `720x576 PAL` - If no VBI data is present.

`720x512 NTSC` / `720x605 PAL` - If VBI data is present.


## Standard Media Template Description (RF Only)


This archive is an FM RF copy of the analogue format [Insert name] this was captured with [Insert Device] at [Insert MSPS] this is the original signal off of the medium before processing past initial signal tracking and pre-amplification a raw master digital copy or medium transfer.

Format: VHS, Video8, SMPTE 1" Type-C (and so on)

TV System: NTSC/PAL/SECAM 

Colour: Yes/Monochrome (No)

Runtime: Hours:Minutes:Seconds:Frames 00:00:00:00

Audio: Yes/No (If Applicable)

Included in this archive is the RF information, log notes [If any] and a self contained binary for the Windows 10 operating system alongside a example decoding command.


## Standard Media Template Description (Full-Set)


This archive is an standard full set for demonstration and archival use, this includes a copy of the analogue format [Insert name] this was captured with [Insert Device] at [Insert MSPS] this is the original signal off of the medium before processing past initial signal tracking and pre-amplification a raw master digital copy or medium transfer.

This also includes de-modulated and time base corrected 4fsc Composite or Y/C .tbc files openable with ld-analyse, and a video file export for standard viewing.

Format: VHS, Video8, SMPTE 1" Type-C (and so on) (cassette type also should be included)

Recording Date: 24.07.2009 

Digitisation Date: (date of RF capture)

Format: VHS-SP (VHS-C Cassette Type for example) 

Capture Format: FM RF (40msps) (Compressed in FLAC)

VCR Used:  Brand Model Year etc 

TV System: NTSC/PAL/SECAM etc

Colour: Yes/Monochrome (No)

Runtime: Hours:Minutes:Seconds:Frames 00:00:00:00

Audio: Yes/No (If Applicable)

Checksums: 

Included in this archive is the RF information, log notes [If any] and a self contained binary for the Windows 10 operating system alongside a example decoding command.

Operating system of software package: Windows 10 64-bit.

Checksums are SHA3-512.

Please visit the project GitHub if you wish to obtain newer versions of the decoders and other tools and or more information past limited example use presented here.

https://github.com/oyvindln/vhs-decode/wiki/ 


## Release Media 


For lost or fallen into obscurity media, IMDB and other metadata providers can provide basic synopsis etc

If possible scan the cover and or any artwork for the media saving it as lossless DNG or Uncompressed TIFF.


## Indexing Keywords & Tags


Copy this set of keywords `;` is the legal separator if you wish to add your own.

Internet Archive:

`VHS;VHS-Decode;ld-decode;ld-analyse;hifi-decode;cvbs-decode;vhs decode;analogue;analog;composite;s-video;.tbc;tbc;time base correction;timebase corrector;timebase corrected;time base corrected format;FM RF;FM RF Capture; FM RF Archive;FFV1;sdr;software defined video decoding;software defined audio decoding;teletext;vbi data;media archives;tv archives`

`VHS;VHS-Decode;teletxt;vbi data;media archives;tv archives;software defined video decoding;FM RF Capture`

Instagram:

`#vhs #supervhs #beta #betamax #video8 #hi8 #tapes #tape #vhsdecode #laserdisc #lddecode #fm #rf #tbc #timebasecorrector #timebasecorrection #analogue #analog #archives #archiving #software #softwaredevelopment #softwaredeveloper #sdr #radio #gnuradio #opensource #opensourcehardware #opensourcesoftware`

YouTube:

`ADC, analog, analogue, analog to digital, AD, DA, CXADC, CX Card, CX23883-39, CX23883, SDR, Software Defined Radio, VHS-Decode, HiFi-Decode, CVBS-Decode, LD-Decode, Time Base Correction, time base corrected format, .tbc, tbc, TBC, Decode, Decode Projects, vhs, beta, betamax, video8, hi8, umatic, umatic sp, teletext, media archives, tools, composite, radio, tapes, tape, opensourcehardware, opensourcesoftware, vbi data, FFV1, timebase corrector, FM RF, FM RF Capture, FM RF Archive, FM RF Archival, software defined video decoding, software defined audio decoding, Linux, GitHub`


## YouTube or Odysee Description


Decoded videos can be presented in various ways, however de-interlaced and upscaled to 4k or 8k brackets is the best way to go for best quality outcomes.

Currently this is with ProRes 4444XQ but codecs like ProRes HQ also work.


Description Example:

``````````
Software: VHS-Decode commit 9bb38e46
Deinterlacer: QTGMC faster w/bob TR2=2
VCR: Panasonic NV-HD630
RF Capture Device: CX23883-39 w/40msps crystal mod (20mhz/10bit)
RF Amplifier: AD8367
Tape: E180 SP
Date of Recording:
Date of Capture: 

VHS-Decode Wiki: https://github.com/oyvindln/vhs-decode/wiki/
VHS-Decode Reddit: https://www.reddit.com/r/vhsdecode/
Domesday86 discord: https://discord.gg/pVVrrxd
```````````


## Internet Archive Derivatives

No Derivatives Notation

Create a file called

`_rules.conf`

Containing Just

`CAT.ALL`