# How & What to Capture?

HIFI audio capture is the same practice as you would for video, but using the Audio RF point instead, though due to how HiFi is recorded if the playback hardware is out of spec this can make viable easily decoable captures harder.

It's recommended to do audio capture with your video RF capture to keep things in sync, ideally alongside refrance to check for drift or dropout.

**Linear Audio is a Baseband format**, this is the same as normal audio cassete tapes, heads read it and send it on directly to an amplifyer/speakers.

**HiFi Audio is a Frequency Modulated (FM) format**, which means more information can be encoded at the cost of extra circuits to de-modulate to baseband for playback allowing for a much higher range of information to be saved. 

# Signal Range On Tape

100hz-10khz - Linear 

20hz-20khz - HiFi

Now HiFi audio is not the same as video it only requires 10msps or 5mhz of bandwidth over the 20msps or more recommended for video, as such audio takes up less space feel free to capture higher and downsample later. 

For Linear audio, the only recommendation is keep the heads clean and use conventional capture methods, eg conventional SDI equipment, line-in or external audio interfaces & recorders like current Zoom F3/Sound Devices MixPre II 24bit & 32bit float units these are ideal due to low self-noise and ease of short cable run use.

## Types of Audio on VHS & SVHS

FM HiFi Stereo (CH1/CH2) (1 Signal Modulated)

Linear Mono (CH1) (1 Signal Baseband)

Linear Stereo (CH1/CH2) (2 Signals Baseband)

[Linear Time Code](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles) (CH2) (1 Signal Baseband) (Broadcast Decks) (SMPTE 12M LTC)

Dolby Stereo (CH1/CH2) (2 Signals Baseband) (1980's Prosumer & Broadcast Decks)

PCM Stereo (1 Signal Modualted) (Used on rare SVHS PCM decks)

## Types of Audio on D-VHS and W-VHS

These formats are all digital audio. 

## Types of Audio on Video8 & High8

HiFi Stereo (CH1/CH2) - Carrier Modualted with TimeCode/Video

PCM Stereo (CH1/CH2) - Carrier Modualted with TimeCode/Video
## HiFi Decode installation and usage.

HiFi decode converts the FM signal into standard digital audio in a simple 1 command workflow.

RF Input --> Demodulation --> Noise Reduction --> 192khz 24bit FLAC File

[VideoMem's HiFi Decode Branch](https://github.com/VideoMem/ld-decode/tree/hifi-decode)

`git clone https://github.com/VideoMem/ld-decode.git`

`cd ld-decode`

`git checkout hifi-decode`

Rename the folder to hifi-decode and use `git pull hifi-decode` to update.

### There is also the original tool for inspection and tinkering

[VideoMem's Superheterodyne Decoding Tools](https://github.com/VideoMem/Superheterodyne-decoding-tools) a [GNU Radio](https://www.gnuradio.org/) script-based HiFi decoding tool. (Ouputs 16-bit 192khz PCM)

## File Input Support

FLAC Compressed Captures, RAW Uncompressed Captures 8-bit or 16-bit

## Required Dependencies To Install:

    sudo pip3 install -I soundfile==0.10.3.post1

## Usage

Infile **RF Data**, outfile **Audio Data** must have .wav or .flac extention at the end outherwise it will be an extentionless output.

## Example Usage Command

    ./hifi-decode -t 8-p --cxadc HiFI-Audio-PAL-DdD.lds hifi-decode-output.flac

## TV System

`n` - NTSC

`p` - PAL

## Sample Rate Commands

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

`--h8` Sony 8mm formats, Video8 & High8 HiFi tape format

`--gnuradio` Opens ZMQ REP pipe to gnuradio at port 5555, the samplerate for gnuradio is 8388608 Hz

## HiFi Decode Output Formats

24-bit 192khz FLAC .FLAC (Defualt)

24-bit 192khz PCM  .WAV (Arguments to be implemented)

Support to be later added for: (Arguments to be implemented)

16-bit / 24-bit / 32-bit Float PCM/FLAC

Sample rate options: 48k / 96k / 192k 

## HiFi Decode Notes

HiFi is recorded within a defined limited range the futher it deviates from that range the more likey it is to have or cause interfrance typiically with the lumanance channel, hifi-decodes abbility to compensate and track this is currently limited compared to a physical VCR. 

With `--bg` you will see somthing like the following as it guesses and finds the L/R carriers.

    L carrier found at 1.65 MHz, R carrier found at 1.80 MHz


#### Good Calibration / Tape In Spec


    Decoding speed: 7889 kFrames/s
    Bias L 7.07 kHz, R 5.29 kHz (good player/recorder calibration)
    Progress [##########################              ] 65.54%

#### Bad Calibration or Tape Recorded Out of Spec

    Decoding speed: 7889 kFrames/s
    Bias L -10.00 kHz, R -0.33 kHz
    WARN: the player or the recorder may be uncalibrated and/or
    the standard and/or the sample rate specified are wrong
    Progress [##                                      ] 4.93%

Example of a badly clibrated VCR the left channel has terrible noise but the right is perfect [Link ](https://github.com/oyvindln/vhs-decode/wiki/assets/hifi-decode/bad-calibration-example.wav)

# ADAT Audio Tapes

ADAT tapes are audio instead of video it's just all digital modulated audio, research has begun into this format samples are needed and decks are needed for testing.

# Mixed Signal Capture? (VHS/SVHS)

As this idea has been tried sadly to no avail causing interference issues so the only option with currently available hardware is septate capture, unless the frequency is shifted with some from of in-the-middle hardware.

# Processing Recommendations?

The [EBU R128 Standard](https://github.com/oyvindln/vhs-decode/wiki/Documents) or -11 LUFS normalisation is recommended as its widely used in broadcast/online production this can be done with [StaxRip](https://github.com/staxrip/staxrip) or with [FFMPEG](https://github.com/slhck/ffmpeg-normalize#ebu-r128-normalization) tools.

# PCM Audio & PCM Tapes

While quite rare, there is PCM standard audio on some VHS tapes, but there is numarus formats that are PCM audio only.

PCM Audio Decoder

<https://github.com/Fagear/SDVPCMdecoder>

Reading & Writing PCM audio onto tape via hardware

<https://pcm.vcd.digital/>
