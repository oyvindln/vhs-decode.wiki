# How & What to Capture?


**HiFi Audio is a Frequency Modulated (FM) format**, which means more information can be encoded at the cost of extra circuits to de-modulate to baseband for playback allowing for a much higher range of information to be saved.

**Linear Audio is a Baseband format**, this is the same as normal audio cassette tapes, heads read it and send it on directly to an amplifier and or speakers/headphones.

It's recommended to always do some form of standard audio/video capture with your video RF capture to have a sync reference, this makes it easy to check for drift or dropout.

HiFi audio capture is the same practice as you would for video, but using the Audio FM RF point instead, though due to how HiFi is recorded if the playback hardware is out of spec or tracking slightly off this can cause drastic differences so its a little more fiddly.


# Signal Range On Tape


HiFi audio only requires 10msps or 5mhz of bandwidth half the 20msps or more recommended for video, as such audio takes up less space feel free to capture higher and downsample later.

Linear audio, as its a baseband signal requires direct capture as such its recommended to keep the linear heads clean and use conventional methods, eg SDI equipment, line-in or external audio interfaces & recorders like current Zoom F3/Sound Devices MixPre II 24-bit Integer & 32-bit float units these are ideal due to low self-noise.


## Recorded Information Range


100hz~15khz - Linear 

20hz~20khz - HiFi


## Types of Audio on VHS & SVHS

FM HiFi Stereo (CH1/CH2) (1 Signal Modulated)

PCM Stereo (1 Signal Modulated) (Used on rare SVHS PCM decks)

Linear Mono (CH1) (1 Signal Baseband)

Linear Stereo (CH1/CH2) (2 Signals Baseband)

[Linear Time Code](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles) (CH2) (1 Signal Baseband) (Broadcast Decks) (SMPTE 12M LTC)

Dolby Stereo (CH1/CH2) (2 Signals Baseband) (1980's Prosumer & Broadcast Decks)


## Types of Audio on D-VHS and W-VHS


These formats are all digital audio. 


## Types of Audio on Video8 & Hi8


HiFi FM Stereo (CH1/CH2) - Carrier Modulated with TimeCode/Video (Video8/Hi8)

PCM Stereo (CH1/CH2) - Carrier Modulated with TimeCode/Video (Hi8)

Video/Audio/Timecode is one one signal RF point.

# HiFi Decode


HiFi decode converts the FM signal into standard digital audio in a simple 1-command decode workflow.

RF Input --> Demodulation --> Noise Reduction --> 192khz 24bit FLAC File


## Installation

### Required Dependencies To Install


Install Sound File

    sudo pip3 install -I soundfile==0.10.3.post1

Install GNU Radio

    sudo apt-get install gnuradio

Install Zmq

    sudo apt-get install libzmq3-dev


## Getting HiFi Decode 


[VideoMem's HiFi Decode Branch](https://github.com/VideoMem/ld-decode/tree/hifi-decode)

`git clone https://github.com/VideoMem/ld-decode.git`

`cd ld-decode`

`git checkout hifi-decode`

Rename the new ld-decode folder to hifi-decode.


## How to update?


Use while inside the directory

    git pull hifi-decode


## File Input Support


FLAC Compressed & RAW Uncompressed Captures 8-bit or 16-bit


## Usage


Infile **RF Data**, outfile **Audio Data** must have .wav or .flac extension at the end otherwise it will be an extension-less output and your default system audio player will not open the file automatically for example. 


## Example Usage Command


    ./hifi-decode -t 8 -p -f 40 HiFI-Audio-PAL-DdD.s16 hifi-decode-output.flac


## TV System


`n` - NTSC

`p` - PAL


## Sample Rate Commands


`f` Manual Input Hz, Mhz, Ghz.


### For DomesDayDuplicator Captures:


`-f 40`

**Note:** that 10-bit packed or `.lds` output does not *currently* work you need to use FLAC compressed or `.raw`/`.s16` in 16-bit singed mode you can do this on initial capture within the DdD app or compress/unpack after the fact.


### For CX Card Captures:


`--cxadc`    28.6 MHz/8-bit  (8fsc)

`--cxadc3`   35.8 MHz/8-bit  (10fsc) 

`--10cxadc`  14.3 MHz/16-bit (4fsc) (Technically 4fsc NTSC)

`--10cxadc3` 17.9 MHz/16-bit (5fsc) (Technically 4fsc PAL)


## HiFi Decode Control Options


`--bg` Forces guessing of the carrier bias.

`-t` To set the threads for parallel decoding.

`--original` To force the use of vhs-decodes fm demodulation.

`--preview` Enables a faster decoder for real-time preview. (faster and noisier)

`--noise_reduction NOISE_REDUCTION` Set noise reduction on/off (default is on)
                                        
`--auto_fine_tune AUTO_FINE_TUNE` Set auto-tuning of the analogue front end on/off (useful for mixed standards tapes)

`--NR_sidechain_gain` Sets the noise reduction envelope tracking sidechain gain (default is 33). Range (20~100): 100 being a hard gate effect, operating range should be 40 and below (dynamic range decompressor adjustment smaller = more aggressive)

`--h8` Sony 8mm formats, Video8 & Hi8 HiFi tape format

`--gnuradio` Opens ZMQ REP pipe to GNURadio at port 5555, the sample rate for GNURadio is 8388608 Hz


## HiFi Decode Output Formats


24-bit 192khz FLAC (.FLAC) (Default)

24-bit 192khz PCM  (.WAV) (Arguments to be implemented)

Support to be later added for: (Arguments to be implemented)

16-bit / 24-bit / 32-bit Float PCM/FLAC

Sample rate options: 48k / 96k / 192k 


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


As this idea has been tried sadly to no avail causing interference issues so the only option with currently available hardware is septate capture unless the frequency is shifted with some form of in-the-middle hardware.


# Processing Recommendations?


The [EBU R128 Standard](https://github.com/oyvindln/vhs-decode/wiki/Documents) or -11 LUFS normalisation is recommended as its widely used in broadcast/online production this can be done with [StaxRip](https://github.com/staxrip/staxrip) or with [FFmpeg](https://github.com/slhck/ffmpeg-normalize#ebu-r128-normalization) tools.


# ADAT Audio Tapes

[DD86 Discord Notes](https://discord.com/channels/665557267189334046/687532251868823553/1136819104964161546)

16-bit & 20-Bit PCM AUDIO (upto 8 tracks)

ADAT / ADAT II

ADAT tapes are audio instead of video it's just all digitally modulated audio, research has begun into this format samples are needed and decks are needed for testing.

<img src="assets/images/RF-Analysis/ADAT_1.png"  width="300" height="">

ADAT data is stored as plain old FSK (frequency shift keying)

<img src="assets/images/RF-Analysis/ADAT_3.png"  width="300" height="">

Here's the overall pattern here:

7 30-bit packets, then the 10x repeating data, then a tone, then 3 more 30-bit packets, then 10x repeating data, then 4 more 30-bit packets, followed by a tone

<img src="assets/images/RF-Analysis/ADAT_4.png"  width="300" height="">

We can actually grab bits from this! Tracking is still off of course

Centre frequency is 1.6MHz at SP playback speed

Bottom tone is constant. While this is going on a secondary carrier above it switches between two tones


# PCM Audio & PCM Tapes



While quite rare, there is PCM standard audio on some VHS tapes, but there are numerous formats that are PCM audio only and this uses the video track to store PCM data blocks visually. 


## PCM Audio Decoder & Hardware


[SDVPCM Decoder](https://github.com/Fagear/SDVPCMdecoder)

[PCM VCD Digital](https://pcm.vcd.digital/)

