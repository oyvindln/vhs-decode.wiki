# VHS Decode Command List

-f 	Frequency Adjust in intergers of hz, mhz, ghz or 8fsc/4fsc etc	Manual setting of capture file input frequency of the RF capture

-t	Threads	Sets Number of CPU threads deafult is 1, there is no limit but decode only levrages around 6 threads (upto 2fps)

-l 	Set decode length by number of frames

-s	Jump to x frame sets starting frame in file

--start_fileloc	Jump to x sample	Jumps ahead to any given sample in the capture

--noDOD	Disables Drop Out Detection Defualt is on

--noAGC	Disables ACG	Disables the Automatic Gain Control image brightness/gamma levels use if fluctuating

-ct	Enables Chroma Trap	Intended to reduce chroma interference on the main luma signal

-sl	Sharpness Level	0-100 Value sets the level of visual sharpness

-nocomb	Disables Croma Combing	Disable's internal chroma comb filter

-noclamp	Disable blanking DC offset clamping/compensation

-p 	Region set PAL	Fully Supported.

-n  	Region set NTSC	Fully Supported.

-pm	Region set PAL-M	Experimental.

--NTSCJ	Region set NTSC-J	Fully Supported.

--cxadc	28.6 MHz/8-bit 	Stock Crystal Native 8xFsc 8bit Unassined Sampling Mode

--cxadc3	35.8 MHz/8-bit	Stock Crystal Native 4xFsc 16bit Filtered Vertical Blanking Interval Data

--10cxadc	14.3 MHz/16-bit 	Stock Crystal 1.25x  8xFsc 8bit Unassined Sampling Mode

--10cxadc3	17.9 MHz/16-bit	Stock Crystal 1.25x  4xFsc 16bit Filtered Vertical Blanking Interval Data

-nodd	Disable diff demod	?

-U	Decode u-matic Tape	Enables Umatic tape decoding

-tf	Sets tape format ''VHS''  ''SVHS'' ''UMATIC''	Selects tape format default is VHS

-nld	Non Linear Deemphasis	Enables, can help reduce ringing and oversharpening. (WIP). (Used for hi-band formats and VHS LP/SP)

-cafc	Chroma Automatic Frquency Control	Enables, downconverted chroma carrier AFC (Automatic freq. control), implies --recheck_phase

-T	If set to 0 or 1, force use of video track phase.	?

-L	Multiply top/bottom IRE in json by 1 +/- this value	Black/Video Level Ajust used to avoid clipping on RGB conversion in chroma decode

--dod_h	Dropout detection hysteresis	The RF level needs to go above the dropout threshold multiplied by this for a dropout to end

--dod_t_abs	RF Dropout level threshold absolute value	Note that RF levels vary greatly between tapes and recording setups

-D	RF Dropout level fraction 	Threshold for dropouts as percentage of average (in decimal)

--high_boost	Multiplier for boost to high RF frequencies	Uses default if not specified. Subject to change

--notch	define the center frequency	Optional built-in notch (bandpass) filter.
--notch_q	define Q factor	^ Intended primarily for reducing noise from interference decoder already compensates based on tape type though!

--debug	Enables Verbose Debugging 	Better Logging Information

-sclip 	Sets logger verbosity level to debug	Better Logging Information

-drh	Horizontal Sync Check	Corrects warping in the horizontal lines and corrects the line start position of video frame

-dp demodblock	Displays Raw Demodulated Video & Frequency Spectrum Debugging video directly makes a pop-up window per each thread so -t 32 would give you 32 GUI windows etc


# Chroma Decoding Command list

-i, --input          Name of the input, without extension. (mandatory)

-v, --videosystem    Either pal or ntsc. Default is pal

-a, --audio          Optional Audiotrack to mux with generated video

-s, --start          Specify the start frame number

-l, --length         Specify the length (number of frames to process)

-f, --full           Sets output to full-frame e.g 1135x625 PAL & 910x525 NTSC
