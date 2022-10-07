# How & What to Capture?

This only really applies to HIFI audio capture same practice as you would for video, but using the Audio RF point instead.

It's recommended to do audio capture with your video RF capture to keep things in sync.

**Linear Audio is a Baseband format**, this is the same as audio tapes heads read it and send it on directly to speakers.

**HiFi Audio is a Modulated format**, which means more information can be encoded at the cost of extra circuits to de-modulate to baseband for playback.

Now HiFi audio is not the same as video it only requires 10msps or 5mhz of bandwidth over the 17.9-20mhz recommended for video as such audio takes up less space feel free to capture higher and downsample later.

For Linear audio, the only recommendation is keep heads clean and use conventional capture methods, eg conventional SDI equipment, line-in or external audio interfaces and external recorders like current Zoom/Sound Devices 24bit & 32bit these units are ideal due to low self-noise and ease of short cable run use.

## Types of Audio on VHS / SVHS

FM HiFi Stereo (1 Signal Modulated)

Linear Mono (CH1) (1 Signal Baseband)

Linear Stereo (CH1/CH2) (2 Signals Baseband)

[Linear Time Code](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles) (CH2) (1 Signal Baseband) (Broadcast Decks) (SMPTE 12M LTC)

Dolby Stereo (2 Signals) (1980's Prosumer & Broadcast Decks)

## HiFi Decode (HiFi RF Into audio) installation and usage.

[VideoMem's HiFi Decode Branch](https://github.com/VideoMem/ld-decode/tree/hifi-decode)

`git clone https://github.com/VideoMem/ld-decode.git`

`cd ld-decode`

`git checkout hifi-decode`

Rename the folder to hifi-decode and use `git pull hifi-decode` to update.

There is also the original GNU radio script:

[VideoMem's Superheterodyne Decoding Tools](https://github.com/VideoMem/Superheterodyne-decoding-tools) a [GNU Radio](https://www.gnuradio.org/) script-based HIFI decoding tool. (Ouputs 16-bit 192khz PCM)

## File Input Support

FLAC Compressed Captures, RAW Uncompressed Captures

## Required Dependencies To Install:

`sudo pip3 install -I soundfile==0.10.3.post1`

## Usage

Infile **RF Data**, outfile **Audio Data** must have .wav extention at the end.

## Example Commands

./hifi-decode -p --cxadc HiFI-Audio-PAL-DdD.lds hifi-decode-output.flac (or .wav)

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

`--h8` Video8 & High8 HiFi tape format

`--gnuradio` Opens ZMQ REP pipe to gnuradio at port 5555, the samplerate for gnuradio is 8388608 Hz

## HiFi Decode Output Formats

24-bit 192khz FLAC .FLAC (Defualt)

24-bit 192khz PCM  .WAV (Arguments to be implemented)

Support to be later added for: (Arguments to be implemented)

16-bit / 24-bit / 32-bit Float PCM/FLAC

Sample rate options: 48k / 96k / 192k 

## Video8 & High8 (8mm)

These formats have a modulated audio signal alongside their video/timecode information single signal capture. (No current decoder)

# ADAT Audio Tapes

ADAT tapes are audio instead of video it's just all digital modulated audio, research has begun into this format samples are needed and decks are needed for testing.

# Mixed Signal Capture? (VHS/SVHS)

As this idea has been tried sadly to no avail causing interference issues so the only option with currently available hardware is septate capture.

# Processing Recommendations?

The [EBU R128 Standard](https://github.com/oyvindln/vhs-decode/wiki/Documents) or -11 LUFS normalisation is recommended as its widely used in broadcast/online production this can be done with [StaxRip](https://github.com/staxrip/staxrip) or with [FFMPEG](https://github.com/slhck/ffmpeg-normalize#ebu-r128-normalization) tools.
