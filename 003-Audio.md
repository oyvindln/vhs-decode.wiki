# How & What to Capture?

This only really applies to HIFI audio capture same practice as you would for video, but using the Audio RF point instead.

It's recommended to do audio capture with your video RF capture to keep things in sync.

**Linear Audio is a Baseband format**, this is the same as audio tapes heads read it and send it on directly to speakers.

**HiFi Audio is a Modulated format**, which means more information can be encoded at the cost of extra circuits to de-modulate to baseband for playback.

Now HiFi audio is not the same as video it only requires 10msps or 10mhz of bandwidth over the 17.9-20msps recommended for video as such audio takes up less space feel free to capture higher and downsample later.

For Linear audio, the only recommendation is keep heads clean and use conventional capture methods, eg conventional SDI equipment, line-in or external audio interfaces and external recorders like current Zoom/Sound Devices 24bit & 32bit these units are ideal due to low self-noise and ease of short cable run use.

## Types of Audio on VHS / SVHS

FM HiFi Stereo (1 Signal Modulated)

Linear Mono (CH1) (1 Signal Baseband)

Linear Stereo (CH1/CH2) (2 Signals Baseband)

[Linear Time Code](https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles) (CH2) (1 Signal Baseband) (Broadcast Decks) (SMPTE 12M LTC) 

Dolby Stereo (2 Signals) (1980's Prosumer & Broadcast Decks)

## How to process VHS audio

VHS Decode does not currently have integrated HiFi audio decoding/conversion integrated but there are solutions:

[VideoMem's Superheterodyne Decoding Tools](https://github.com/VideoMem/Superheterodyne-decoding-tools) a [GNU Radio](https://www.gnuradio.org/) script-based HIFI decoding tool.

## Video8 & High8 (8mm)

These formats have a modulated audio signal alongside their video/timecode information single signal capture. (No current decoder)

# ADAT Audio Tapes

ADAT tapes are audio instead of video it's just all digital modulated audio, research has begun into this format samples are needed and decks are needed for testing. 

# Mixed Signal Capture? (VHS/SVHS) 

As this idea has been tried sadly to no avail causing interference issues so the only option with currently available hardware is septate capture.

# Processing Recommendations?

The [EBU R128 Standard](https://github.com/oyvindln/vhs-decode/wiki/Documents) or -11 LUFS normalisation is recommended as its widely used in broadcast/online production this can be done with [StaxRip](https://github.com/staxrip/staxrip) or with [FFMPEG](https://github.com/slhck/ffmpeg-normalize#ebu-r128-normalization) tools.


