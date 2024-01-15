# HiFi Audio Decoding 


This page is for the full hifi decoder, for realtime or adjustment decoding you want to look at the [RTLSDR Decode](RTLSDR) page.


## Supported Formats 


- VHS & SVHS 
- Video8 & Hi8
- BetaMax


# Capture 


HiFi FM signals can be captured with any basic SDR or ADC system its increably low bandwith compared to video so the RTLSDR is a go to for DdD users and anouther CX Card is a go to for desktop or users that want a syncroniced capture setup.


# HiFi Decode


HiFi decode converts the FM signal into standard digital audio in a simple 1-command decode workflow.

`RF Input` --> `Demodulation` --> `Optional Noise Reduction` --> `192khz 24bit FLAC Audio File`

FLAC Compressed & RAW Uncompressed Captures 8-bit or 16-bit are supported.


## Usage


Infile **RF Data**, outfile **Audio Data** must have `.wav` or `.flac` extension at the end otherwise it will be an extension-less output and your default system audio player will not open the file automatically for example. 


## Example Usage Command


Linux/MacOS

    ./hifi-decode -t 8 -p -f 40 HiFI-Audio-PAL-DdD.s16 hifi-decode-output.flac

Windows

    decode.exe hifi --threads 8 --system pal --frequency 40 HiFI-Audio-PAL-DdD.s16 hifi-decode-output.flac


## TV System


`--system` `pal` / `ntsc`

`-n` - NTSC

`-p` - PAL


## Input Sample Rate Commands


`-f` Manual Input Hz, Mhz, Ghz.

`--frequency`

`-f 40` - DomesDay Duplicator (DdD)


### DomesDay Duplicator Users:


**Note:** You need to use FLAC compressed or capture in 16-bit singed `.raw` and rename it to `.s16`, if capturing in 10-bit packed `.lds`, due to lack of ld-lds-converter intergration the files **not decode** and will require using:

    ld-lds-converter -u input.lds --debug --unpack --input input.lds --output output_40msps_16-bit.s16
    
To unpack your capture to 16-bit singed, this is very much worth noting for Video8/Hi8 users with 1 RF capture file.


## Using FLAC Compressed Captures Via Pipe

    ld-ldf-reader input-hifi.flac | hifi-decode - --pal -f 40 --audio_rate 48000 Decoded_Output.flac


### For CX Card Captures:


`--cxadc`    28.6 MHz/8-bit  (8fsc)

`--cxadc3`   35.8 MHz/8-bit  (10fsc) 

`--10cxadc`  14.3 MHz/16-bit (4fsc) (Technically 4fsc NTSC)

`--10cxadc3` 17.9 MHz/16-bit (5fsc) (Technically 4fsc PAL)


## HiFi Decode Control Options


`--gain` Sets Amplitude size/volume useful for avoiding clipping. (i.g `0.5` = 50%) (default is `1.0`)

`--bg` Forces guessing of the carrier bias.

`-t` To set the threads for parallel decoding. (Can support real-time with enough threads)

`--original` To force the use of vhs-decodes fm demodulation.

`--preview` Enables a faster decoder for real-time preview. (faster and noisier)

`--noise_reduction NOISE_REDUCTION` Set noise reduction on/off (default is on)
                                        
`--auto_fine_tune AUTO_FINE_TUNE` Set auto-tuning of the analogue front end on/off (useful for mixed standards tapes)

`--NR_sidechain_gain` Sets the noise reduction envelope tracking sidechain gain (default is 33). Range (20~100): 100 being a hard gate effect, operating range should be 40 and below (dynamic range decompressor adjustment smaller = more aggressive)

`--h8` Sony 8mm formats, Video8 & Hi8 HiFi FM.

`--gnuradio` Opens ZMQ REP pipe to GNURadio at port 5555, the sample rate for GNURadio is 8388608 Hz

`--overwrite` Overwrites local file if named file already exsists.


## HiFi Decode Output Formats


| Sample Rate | Bit Depth | Codec | Container | Implimented | 
|-------------|-----------|-------|-----------|-------------|
| 192khz      | 24-bit    | FLAC  | .FLAC     | Yes         |
| 192khz      | 24-bit    | PCM   | .WAV      | No          |
| 192khz      | 16-bit    | FLAC  | .FLAC     | No          |
| 192khz      | 16-bit    | PCM   | .WAV      | No          |
| 48khz       | 24-bit    | FLAC  | .FLAC     | No          |
| 48khz       | 24-bit    | PCM   | .WAV      | No          |
| 48khz       | 16-bit    | FLAC  | .FLAC     | No          |
| 48khz       | 16-bit    | PCM   | .WAV      | No          |


## HiFi Decode Notes


HiFi is recorded within a defined limited range the further it deviates from that range the more likely it is to have or cause interference with the luminance channel.

With `--bg` you will see something like the following as it guesses and finds the L/R carriers.

    L carrier found at 1.65 MHz, R carrier found at 1.80 MHz


#### Good Calibration / Tape In Spec


    Decoding speed: 7889 kFrames/s
    Bias L 7.07 kHz, R 5.29 kHz (good player/recorder calibration)
    Progress [##########################              ] 65.54%


#### Bad Calibration / Tape Recorded Out of Spec


    Decoding speed: 7889 kFrames/s
    Bias L -10.00 kHz, R -0.33 kHz
    WARN: the player or the recorder may be uncalibrated and/or
    the standard and/or the sample rate specified are wrong
    Progress [##                                      ] 4.93%


For example, in a badly calibrated VCR, the left channel is noisy and the right is clean, you can check this by selecting left or right playback in VLC with quick test captures.

You can fix this by adjusting tracking as you would normally for video and fine-adjusting pots on higher-end VCRs.


## There is also the Videomem's original tool for inspection and tinkering


[VideoMem's Superheterodyne Decoding Tools](https://github.com/VideoMem/Superheterodyne-decoding-tools) a [GNU Radio](https://www.gnuradio.org/) script-based HiFi decoding tool. (Ouputs 16-bit 192khz PCM)


# Mixed Video/Audio Signal Capture? (VHS/SVHS)


As this idea has been tried sadly to no avail causing interference issues so the only clean option is capture with syncronoied [CX Cards](CX-Cards) or a [RTL-SDR](RTLSDR)unless the frequency is shifted with some form of in-the-middle hardware.

Video8/Hi8 can have PCM Digital which can only be captured with a Digital8 camcorder/deck but HiFi FM is the standard audio format and captured alongside Video/Timecode as they are on diffrent carriers.


# Processing Recommendations?


The [EBU R128 Standard](https://github.com/oyvindln/vhs-decode/wiki/Documents) or -11 LUFS normalisation is recommended as its widely used in broadcast/online production this can be done with [StaxRip](https://github.com/staxrip/staxrip) or with [FFmpeg](https://github.com/slhck/ffmpeg-normalize#ebu-r128-normalization) tools.

De-poping can be done very effectivly with modern tools like [iZotope RX](https://www.izotope.com/en/products/rx.html)
