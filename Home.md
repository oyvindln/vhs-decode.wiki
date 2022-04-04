![vhs-decode logo](https://github.com/oyvindln/vhs-decode/blob/vhs_decode/docs/vhs-decode_logo_256px.png)

# Summary

This is the VHS-Decode Wiki maintained primarily by [harrypm](https://github.com/harrypm) (harry@opcomedia.com),
Inside this wiki and its pages, you will find technical guidance and notations for modifying VCR's, capturing original modulated RF signals off of tapes, and processing them into video.

## Concept of VHS-Decode

This solution currently offers an affordable way to create a 1:1 copy of the tracked analogue signal on tape mediums allowing full "after the fact" broadcast level processing & manipulation with integrated full-frame Time Base Correction

[LaserDisk](https://github.com/happycube/ld-decode) and [CD Decode](https://github.com/happycube/cd-decode) are also a thing!

# Current capture chains today look like the following:

## The Hardware Chain

VCR/VTR Device -> RAW Frequency Modulated Signal -> RF Tap to 50Ohm BNC Fixed -> 50Ohm Cable From VCR/VTR -> RF Capture Hardware -> 10-bit ADC -> 8-bit, 16-bit, 10-bit, Samples -> RF Data File -> Software Chain.

## The Software Chain

RF Data File -> FLAC Compression (Archive) -> Demodulation & Time Base Correction -> Dropout Correction -> Metadata Export -> Video Generation -> De-interlacing Yes/No? -> 10-bit 4:2:2 FFV1 100-130mbps digital video file.

## Current State & Future

This project currently relies on the integrated control & signal tracking chip that tracks the signal correctly for demodulation, however for well-tracked tapes, VHS-Decode's Time Base Corrector far surpasses prosumer level VCR decks such as an AG-1980P/NV-HS950.

In the future It would be ideal to capture all head drum signals with a custom amp/capture board for now however you can capture the 2 extra signals "Video Tracking Envelope" and "Head Switching Signal" for R&D and future use.

## Index

[[VCR reports|VCR Reports]]

[[The VCR Tap List|https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List]]

[[Command List|https://github.com/oyvindln/vhs-decode/wiki/Command-List]]

[[Technical VHS Specs and Digital Traslations|VHS Specifications]]

[[Acquisition of Signal RF Tapping|https://github.com/oyvindln/vhs-decode/wiki/001-Aqusition-of-Signal-RF-Tapping]]

[[Software Processing|Software Guide]]

[[Audio|https://github.com/oyvindln/vhs-decode/wiki/003-Audio]]

[[Timecode & Subtitles|https://github.com/oyvindln/vhs-decode/wiki/VITC-&-Subtitles]]

[[Tape Support List|https://github.com/oyvindln/vhs-decode/wiki/Tape-Support-List]]

### R&D Section

[[RF Amplification|https://github.com/oyvindln/vhs-decode/wiki/Amplificaiton-R&D]]
