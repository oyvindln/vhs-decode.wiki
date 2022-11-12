## VHS Decode Command List

`--debug`	Enables Verbose Mode Better Logging Information

## Data Input & Processing Speed

`-f` 	Frequency Adjust in integers of hz, mhz, ghz or 4fsc/5fsc/8fsc/10fsc Manual setting of capture file input frequency of the RF capture, recommended sticking to Mhz or CXADC commands, with the DomesDayDuplicator this can be ignored in stock use 16bit 40mhz is the default decoder setting.

`--no_resample` **Experimental** Skips internal resampling to 40mhz, allows lower sample rates i.e 14-20mhz to de-code natively and should allow faster decoding.

`-t`	Threads	Sets Number of CPU threads default is 1, there is no limit but decoding will only use around 8 threads at upto 2fps observed on x86 and upto 5fps on Apple M1 Silicon (single-core & cache speed biased)

`--tf`	& `--tape_format` Sets tape format ''VHS''  ''SVHS'' ''UMATIC'' ''HIGH8'' ''Video8'' ''BETAMAX'' Selects tape format (default is VHS)

## Time & Location Control

`-s`  Jumps ahead to any given frame in the capture.

`--start_fileloc` Jumps ahead to any given *sample* in the capture.

`-l` Limits decode length to *n* frames.

`-t` Defines the number of processing threads to use during demodulation.

## Decode TBC - Time Base Correction Control

`--sl`	Sharpness Level	0-100 Value sets the level of visual sharpness, default 0, Higher values are better suited for plain, flat images i.e. cartoons and animated material, as strong ghosting can occur (akin to cranking up the sharpness on any regular TV set.)

`-L`	Multiply top/bottom IRE in JSON by 1 +/- this value controls Black/White video levels, adjustment can be used to avoid clipping on RGB conversion in chroma decode.

`--recheck_phase` Re-check chroma phase on every field. (No effect on U-matic)

![--recheck_phase](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Gifs/Phase-Recheck.gif)

`--drh` `--disable_right_hsync`	Horizontal Sync Check,	Corrects warping in the horizontal lines and corrects the line start position of the video frame, this option Disables the use of the right side of hsync for lineloc detection (old behaviour)

`--dp demodblock` Displays Raw Demodulated Frequency Spectrum Graphs, makes a pop-up window per each thread so -t 32 would give you 32 GUI windows etc

![--dp demodblock](https://github.com/oyvindln/vhs-decode/wiki/assets/images/graphics/dp-demodblock-matplotlib-figure.png)

`--level_detect_divisor` (Default 2) **Experimental** (May lower processing time)
Currently, 1-6 value, 1 every sample, 2 every other sample and so on, Changes vsync serration code only use every nth sample when determining sync/blank levels.

`--noAGC`	(deprecated, already disabled by default) Disables Automatic Gain Control image brightness/gamma levels use if fluctuating

`--AGC` Enables Automatic Gain Control

`--ct`	        Enables Chroma Trap Intended to reduce chroma interference on the main luma signal, Recommended to use if seeing banding or checkerboarding on the main luma .tbc in ld-analyse.

`--nocomb`	Disables Croma Combing	Disable's internal chroma comb filter

`--noclamp`	Disable blanking DC offset clamping/compensation

`--sclip` 	Enables Sync Clipping

`--nodd`	Disable diff demod

`--nld`	Non-Linear Deemphasis	Enables, can help reduce ringing and oversharpening. (WIP). (Used for hi-band formats and VHS LP/SP)

`--dp` & `--debug_plot` Do a plot for the requested data, separated by whitespace. Current options are: "
    + plot_options
    + ".",

## Dropout Correction & Compensation

`-D`	RF Dropout level fraction	Threshold for dropouts in percentage of average (in decimal)

`--noDOD`	Disables Drop Out Detection Default is on

`--dod_h`	Dropout detection hysteresis	The RF level needs to go above the dropout threshold multiplied by this for a dropout to end

`--dod_t_abs`	RF Dropout level threshold absolute value	Note that RF levels vary greatly between tapes and recording setups

## Advanced Frequency Controls

`--fallback_vsync` Enable vsync detect fallback. (Will be enabled by default after further testing)

`--cafc`	Chroma Automatic Frequency Control Enables, downconverted chroma carrier AFC (Automatic freq. control), implies --recheck_phase

`-T`	If set to 0 or 1, force use of video track phase.	?

`--high_boost`	Multiplier for boost to high RF frequencies	Uses default if not specified. Subject to change

`--notch` define the centre frequency for the optional built-in notch "bandpass" filter.

`--notch_q` define Q factor Intended primarily for reducing noise from interference however, the decoder logic already compensates based on tape type and TV System values.

## TV Colour System Setting

`-n` = NTSC Fully Supported.

`-p` = PAL Fully Supported.

`-pm` = PAL-M Experimental.

`--NTSCJ` = NTSC-J Fully Supported.

`--MESECAM` = MESECAM Support Added.


## CXADC Sample Rates (Stock)

`--cxadc`    28.6 MHz/8-bit  (8fsc) 	Stock Crystal Native 8xFsc 8bit Unsigned Sampling Mode

`--cxadc3`   35.8 MHz/8-bit  (10fsc)	Stock Crystal Native 4xFsc 16bit Filtered Vertical Blanking Interval Data

`--10cxadc`  14.3 MHz/16-bit (4fsc)	Stock Crystal 1.25x  8xFsc 8bit Unsigned Sampling Mode

`--10cxadc3` 17.9 MHz/16-bit (5fsc)	Stock Crystal 1.25x  4xFsc 16bit Filtered Vertical Blanking Interval Data

# Gen Chroma Script / Chroma Decoder Combined Command-List

**Simple Use Example:** `./gen_chroma_vid.sh input.tbc output`

Outputs an FFV1 4:2:2 .mkv video file to the same directory as the TBC file.

**Note!** inputs and outputs can be drag and drop added in Ubuntu/Mint GUI environments.

## Basic Operation

`-i` or `--input`                                 

Name of the input, without extension. This option is mandatory.

`--input-json` <filename>

Specify the input JSON file

`-v` or `--videosystem`                           

Manually sets video system PAL/NTSC etc (This is now automatic based off .json file)

`-a` or `--audio`                                 

Optional Audio track (*.wav, mp3, aac et. al.) to mux with generated video.

`-s` or `--start`                                 

Specify the start frame number.

`-l` or `--length`                                

Specify the length (number of frames to process)

`-f` or `--full`                                  

Sets output to full-frame of video signal 1135x625 PAL & 910x525 NTSC (Currently **Experimental**)

## Post Decode TBC - Time Base Correction Control

`--chroma-gain`  (Saturation) Gain factor applied to chroma components (default 1.5 for PAL, 2.0 for NTSC)

`--chroma-phase` (Hue) Phase rotation applied to chroma components (degrees; default 0.0)

`-b` or `--blackandwhite` Output video in black and white.

## Image Colour & Frame Size Output Control

Pixel formats (colour encoding) are currently: 

`-p` or `--output-format` <output-format> (FFmpeg output formats; default yuv422p10le "4:2:2 10bit")

RGB - `RGB48` (RGB 16-16-16)

10Bit 4:2:2 - `YUV422P10LE`

10Bit 4:4:4 - `YUV444P16`

16bit Grey Scale - `GRAY16`

`--pad` or `--output-padding` <number> Pad the output frame to any multiple of 2 (needs testing)

`--ffll`,
`--first_active_field_line <number>` The first visible line of a field. 

Range's 

1-259 for NTSC (default: 20) 

2-308 for PAL (default: 22)

`--lfll`,
`--last_active_field_line <number>`   The last visible line of a field. 

Range's 

1-259 for NTSC (default:259) 

2-308 for PAL (default: 308)

`--ffrl`,
`--first_active_frame_line <number>` The first visible line of a frame. 

Range's 

1-525 for NTSC (default: 40) 

1-620 for PAL (default: 44)

`--lfrl`,
`--last_active_frame_line <number>` The last visible line of a frame. 

Range's 

1-525 for NTSC (default:525)

1-620 for PAL (default: 620)

Example: use case of these commands `--ffll 2 --lfll 308 --ffrl 2 --lfrl 620` Will for example set your output to give you the top VBI area producing an image like this on SVHS: 

![VITC Frame Export Example](https://github.com/oyvindln/vhs-decode/wiki/assets/images/VITC/SVHS-VITC-Example-Harry.png)

Example: use case of these commands `--ffll 2 --lfll 308 --ffrl 118 --lfrl 548` Will for example set your output to crop the render for 16:9 widescreen modes producing an image like this on VHS: (928x432) 

![Walking-Around-Garden-QTGMC](https://user-images.githubusercontent.com/56382624/189020816-6def66b1-3f27-469c-ba39-b5adb1436986.jpg)

## Decoder Control

`-f` or `--decoder` <decoder>  Manually sets chroma decoder to use (default is automatic)

PAL: `pal2d`, `transform2d`, `transform3d`

NTSC `ntsc1d`, `ntsc2d`, `ntsc3d`, `ntsc3dnoadapt`

`-r` or `--reverse`                           

Reverse the field order to second/first (default first/second)

`-t` or `--threads`                           

Specify the number of concurrent CPU processing threads (default number of logical CPUs)

`-q` or `--quiet`                             

Suppress info and warning messages

`-o` or `--oftest`                           

 NTSC: Overlay the adaptive filter map (only used for testing)

`--chroma-nr` <number>                        

NTSC: Chroma noise reduction level in dB (default 0.0)

`--luma-nr` <number>                          

Luma noise reduction level in dB (default 1.0)

`--simple-pal`                                

Transform: Use 1D UV filter (default 2D)

`--transform-mode` <mode>                     

Transform: Filter mode to use (level, threshold; default threshold)"

`--transform-threshold` <number>              

Transform: Uniform similarity threshold in 'threshold' mode (default 0.4)"

`--transform-thresholds` <file>               

Transform: File containing per-bin similarity thresholds in 'threshold' mode"

`--show-ffts`                                 

Transform: Overlay the input and output FFTs (Fast Fourier Transforms)

`--ntsc-phase-comp`                          

 Use NTSC QADM decoder taking burst phase into account (BETA)

## HiFi Decode
## Required Dependencies To Install:

`sudo pip3 install -I soundfile==0.10.3.post1`

## Usage

Infile **RF Data**, outfile **Audio Data** must have .wav extention at the end.

## Example Commands

./hifi-decode -p --cxadc HiFI-Audio-PAL-DdD.lds hifi-decode-output.wav

## TV System

`n` - NTSC

`p` - PAL

## HiFi Decode Sample Rate Commands

`f` Manual Input Hz, Mhz, Ghz.

`-f` 40 For DomesDayDuplicator

`--cxadc`    28.6 MHz/8-bit  (8fsc)

`--cxadc3`   35.8 MHz/8-bit  (10fsc)

`--10cxadc`  14.3 MHz/16-bit (4fsc) (Tehnically 4fsc NTSC)

`--10cxadc3` 17.9 MHz/16-bit (5fsc) (Tehnically 4fsc PAL)

## HiFi Decode Control Options

`--bg` Forces guessing of the carrier bias.

`-t` To set the threads for parallel decoding.

`--original` To force use of vhs-decodes fm demodualtion.

`--preview` Enables a faster decoder for real-time preview. (faster and noisier)

`--noise_reduction NOISE_REDUCTION` Set noise reduction on/off (default is on)
                                        
`--auto_fine_tune AUTO_FINE_TUNE` Set auto tuning of the analog front end on/off (useful for mixed standards tapes)

`--NR_sidechain_gain` Sets the noise reduction envelope tracking sidechain gain (default is 33). Range (20~100): 100 being a hard gate effect, operating range should be 40 and below (dynamic range decompressor adjusment smaller = more aggressive)

`--h8` Video8 & High8 HiFi tape format

`--gnuradio` Opens ZMQ REP pipe to gnuradio at port 5555, the samplerate for gnuradio is 8388608 Hz
