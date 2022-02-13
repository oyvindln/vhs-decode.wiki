## VHS Decode Command List

`--debug`	Enables Verbose Mode Better Logging Information

## Data Input & Processing Speed

`-f` 	Frequency Adjust in intergers of hz, mhz, ghz or 4fsc/5fsc/8fsc/10fsc Manual setting of capture file input frequency of the RF capture, recomended to stick to Mhz or CXADC commands id DomesDayDuplicator is used this can be ignored with a stock unit.

`-t`	Threads	Sets Number of CPU threads deafult is 1, there is no limit but decoding will only use around 8 threads at upto 2fps observed on x86 and upto 5fps on Apple M1 Silicon (single core & cache speed biased)

`-tf`	& `--tape_format` Sets tape format ''VHS''  ''SVHS'' ''UMATIC''	Selects tape format default is VHS

## Time & Location Control

`-s`  Jumps ahead to any given frame in the capture.

`--start_fileloc` Jumps ahead to any given *sample* in the capture.

`-l` Limits decode length to *n* frames.

`-t` Defines the number of processing threads to use during demodulation.

## Time Base Correction Control

`-sl`	Sharpness Level	0-100 Value sets the level of visual sharpness

`-drh` `--disable_right_hsync`	Horizontal Sync Check,	Corrects warping in the horizontal lines and corrects the line start position of video frame, this option Disables use of right side of hsync for lineloc detection (old behaviour)

`-L`	Multiply top/bottom IRE in json by 1 +/- this value	Black/White video level ajust used to avoid clipping on RGB conversion in chroma decode

`--noDOD`	Disables Drop Out Detection Defualt is on

`--noAGC`	Disables Automatic Gain Control image brightness/gamma levels use if fluctuating

`-ct`	Enables Chroma Trap	Intended to reduce chroma interference on the main luma signal

`-nocomb`	Disables Croma Combing	Disable's internal chroma comb filter

`-noclamp`	Disable blanking DC offset clamping/compensation

`--dod_h`	Dropout detection hysteresis	The RF level needs to go above the dropout threshold multiplied by this for a dropout to end

`--dod_t_abs`	RF Dropout level threshold absolute value	Note that RF levels vary greatly between tapes and recording setups

`-D`	RF Dropout level fraction	Threshold for dropouts as percentage of average (in decimal)

`-sclip` 	Enables Sync Clipping

`-nodd`	Disable diff demod

`-nld`	Non Linear Deemphasis	Enables, can help reduce ringing and oversharpening. (WIP). (Used for hi-band formats and VHS LP/SP)

`-dp demodblock`	Displays Raw Demodulated Video & Frequency Spectrum Graphs, makes a pop-up window per  thread so -t 32 would give you 32 GUI windows etc

`-dp` & `--debug_plot` Do a plot for the requested data, separated by whitespace. Current options are: "
    + plot_options
    + ".",

## Advanced Frequency Controls

`--recheck_phase` Re-check chroma phase on every field. (No effect on U-matic)

`-cafc`	Chroma Automatic Frquency Control	Enables, downconverted chroma carrier AFC (Automatic freq. control), implies --recheck_phase

`-T`	If set to 0 or 1, force use of video track phase.	?

`--high_boost`	Multiplier for boost to high RF frequencies	Uses default if not specified. Subject to change

`--notch` define the center frequency	Optional built-in notch "bandpass" filter

`--notch_q`	define Q factor	Intended primarily for reducing noise from interference however the decoder already compensates based on tape type though!

## TV Colour System Setting

`-n` = NTSC Fully Supported.

`-p` = PAL Fully Supported.

`-pm` = PAL-M Experimental.

`--NTSCJ` = NTSC-J Fully Supported.

## CXADC Sample Rates (Stock)

`--cxadc`    28.6 MHz/8-bit  (8fsc) 	Stock Crystal Native 8xFsc 8bit Unassined Sampling Mode

`--cxadc3`   35.8 MHz/8-bit  (10fsc)	Stock Crystal Native 4xFsc 16bit Filtered Vertical Blanking Interval Data

`--10cxadc`  14.3 MHz/16-bit (4fsc)	Stock Crystal 1.25x  8xFsc 8bit Unassined Sampling Mode

`--10cxadc3` 17.9 MHz/16-bit (5fsc)	Stock Crystal 1.25x  4xFsc 16bit Filtered Vertical Blanking Interval Data

# Chroma Decoding Command List

**Example:** `gen_chroma_vid_pal.sh input.tbc -f output.mov`

`-i`  Sets Name of the input, without

`-v`  Sets videosystem Either pal or ntsc.

`-a`  Sets Optional Audiotrack to mux with video

`-s`  Specify the start frame number

`-l`  Specify the length in frames

`-f`  Sets output to full-frame e.g 1135x625 PAL & 910x525 NTSC (Currently **Experimental**)
