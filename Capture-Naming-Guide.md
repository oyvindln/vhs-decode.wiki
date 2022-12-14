# Why a Naming Guide?

Due to ever growing format support and the agnostic, openly standardised methods, the ability to accurately handle, store, communicate and collaborate with sample data is key but also helps you the end user in the long run.

As such this naming guide has been expanded into a basic data management guide.

# The Key Simple Stuff

FLAC compressed final captures are preferred for archival, and long term storage with context of rf data in the name with .vhs .betamax etc giving context to it being flac compressed.

Add VCR/Player/Camara used and or original source of media generation if known.

External .txt or .md or .pdf for supporting documentation files are recommended.

Image data of the physical cassette for easy high resolution scans of labels use a flatbed scanner at 1200dpi although 600dpi or a phone photo will work if thats all you have.

## Checksums

The point of checksums today is to verify a clean file upload or download and backups are still clean, this is both a data corruption/manipulation detection system but an foundation for offline or archival storage systems, if you cant verify something is wrong early it could be too late to recover.

[RapidCRC](https://ov2.eu/programs/rapidcrc-unicode) - Windows GUI Tool

[GTKHash](https://github.com/tristanheaven/gtkhash) - Linux GUI Tool

An combination of CRC/MD5 & Sha3-512 is recommended for data integrity validation.

MD5 is small enough to embed into file names for quick check.

Sha3-512 can be easily stored as a file and within an documentation file for absolute check.

Although FLAC/RAW files have an degree of redundancy and TBC's are header-less so a few bit flips wont destroy captures so easily this process is more about .json & supporting files but the key value is confirming data moved from HDD/SSD or burned to M-Disks for example is an exact copy without system or user errors.

## Formating Captures:

Both - and _ are legal separators i.e will not have system conflicts spaces can however cause command issues so are recommended to not be used in file names if possible.

For Stock CX cards the CXADC Designators can be used i.e cxadc3 etc (list below)

For sample sharing just add an username tag to the beginning of the name.

**MediaName - MediaType - TV System - VCR_Name - Capture_Device - Gain - BitDepth - SampleRate**

#### Example 1: User Submission   

Harrypm-Dialog_2001-vhs-pal-DdD-gain-2.02-Panasonic_AG7150-2022-12-11_04-37-13.lds

#### Example 2:

Dialog_2001-svhs-ntsc-Panasonic_AG1980P-CX_Blue_Stock-gain22-cxadc3-2022-12-11.vhs

#### Example 3:

THX_Disk-ld-pal-CX_White_Modified-Gain5-8-bit-20mhz-2022-12-11.u8

#### Example 4:

EBU_Colourbars-vhs-pal-Panasonic_950B-16msps-8bit-2022-12-11.vhs

Tape type should always be in file name if the .vhs or .svhs or new format extensions are not used i.e the .ldf/.flac/.u16/.u8 etc

## CXADC Designators:

`--cxadc`    28.6 MHz/8-bit  (8fsc)

`--cxadc3`   35.8 MHz/8-bit  (10fsc)

`--10cxadc`  14.3 MHz/16-bit (4fsc) (Tehnically 4fsc NTSC)

`--10cxadc3` 17.9 MHz/16-bit (5fsc) (Tehnically 4fsc PAL)

`-f 20`  20Mhz8-bit  - Standard Current Driver Capture

40msps 8-bit - Modified CX Card (40Mhz Crystal Mod decodes automatically)

## DomesDayDuplicator Designators

`.LDS` 40msps Non-Compressed

`.LDF` 40msps FLAC Compressed

## FLAC Compressed Naming Designator's

VHS    -  .vhs

S-VHS  -  .svhs

Umatic -  .umatic

Video8 -  .video8

High8  -  .hi8

BetaMax - .betamax

BetaCam - .betacam

Video2000 - .v2000

## Information Calculation

### Decode Runtime & Progress:

Frames: 63500

25÷63500 = 2,540 Seconds (TV System 25 PAL 30 NTSC)

2,540 ÷60 = 42.33 (Minutes.Seconds)

### Sample Calculation:

Seconds Times MSPS i.e 40/20/28 and so on.

Seconds: 1817

40 x 1817 = 72,680 * Samples

### Compression Ratio & Percentage Calculation:

158,209,146,880 Bytes - Uncompressed

52,103,563,068 Bytes - Compressed

19,237,694,012 Bytes - Re-sampled Compressed

For Ratio: Uncompressed Divided By Compressed

Ratio: 3.036436235148109

For Percentage: Uncompressed Divided By Compressed Times 100

Percentage: 303.6436235148109

## Formatting An Index File

While there is a lot of data that can be genarated.

RF Capture:
Tape-002-TP-DdD-Gain2.02_PAL_Cap1_2022-04-28_01-04-10.lds

Duration: (Total RF Capture Duration)
00:30:17 HH:MM:SS

Orignal: (Inital Capture Size)
88,514,560 KB

Compressed: (After Compression Size)
29,701,474 KB

Compression Ratio:

## Media Information:

Cassete: ((S)VHS or (S)VHS-C etc)

Condition: Clean, No mould (etc etc)

Tape Name: Title On Cassete

Tape Date or Year: 00.00.0000 DD.MM.YYYY

Tape Format: VHS / SVHS / Umatic / Video8 / High8 / BetaCam / BetaMax (etc)

Tape System: PAL / NTSC / SECAM / NTSC-J

Tape Runtime: 00:00:00:00 (HH:MM:SS:FF Hours Minites Seconds Frames)

Video Modes: (LP & SP etc)

Audio Modes: Linear / HiFi

Timecode: (VITC/LTC Yes/No/Both)

Capture Information:

RF Video Start Point: (If multiple formats cut points should be noted due to decoders fixed format mode though this is only really an issue with VHS/S-VHS)

-s 286
-s 5763

Notes:

From simple to the smallest detail

Scratch, Label's Scanned (ref to scan data location)
Duplicate Made.

Chapter Notes:

HH:MM:SS:FF (Hours Minites Seconds Frames)

02:34:12:03 Event Notation
