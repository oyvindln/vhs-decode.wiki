This Document Explains The Following:

What is a Time Base Corrector

The use of a Time Base Corrector

ITU-R BT.470 IRE Video System Standards

# Acronyms

TBC - Time Base Correction
.TBC - Time base Corrected standard raw video output format

## Summary For Those In the Know.

VHS-Decode has a full-field software TBC with automatic adjusting with vast manual override control parameters that work during the de-modulation process. This results in zero information loss or digital noise/artifacting, assuming the initial capture was clean.

# The Time Base

Intergreatred into the demodulation stage time base correction is an core part of vhs-decode and the stabilised .tbc files it outputs.

Time Base is in simple terms the start and end times of an single signal pluse this means the whole 1135x625 PAL 910x525 NTSC frame but more critically so the top VBI data area and the visual video frame ware miss timed information

Is easy to demonstrate concept of oscilloscope readout with a different use as a visualisation of voltage over x period of time thats an time base.

As such, the analogue signal is visually represented as lines of light in the video signal. If each line's timing is not the same on each frame/field it will look obviously out of place and cause visual distortions. The greater the timing error, the worse, more broken and wonky the resulting video is.

Time base correction re-times these signals to align correctly to the inputted video standard this process is built into the VHS-Decode decoding process.

## Video Black Levels - IRE Values

While this is automatic based on TV system input, this is here for technical & manipulation reference.

IRE is a unit used in the measurement of composite video signals. Its name is derived from the initials of the Institute of Radio Engineers.

A value of 100 IRE was originally defined to be the range from black to white in a video signal.

A value of 0 IRE corresponds to the zero voltage value during the blanking period.

The sync pulse is normally 40 IRE below the zero value.

So, peak to peak, an all white signal should be equal to 140 IRE.

The reason IRE is a relative measurement (percent) is because a video signal may be any amplitude.

This unit is used in the ITU-R BT.470 which defines PAL, NTSC and SECAM video standards.

The Sync signal is embedded between the Luminance and Colour Burst signals. See the following chart for a description of the levels that are expected.

While it is mostly not an needed thing to adjust `-L` command can adjust it 1 +/-


## IRE Values In TV System's

Sync level	Blanking level	Reference black	Reference white	Peak level	Burst Amplitude

**NSTC-J** is just 0 IRE

**NTSC** - The National Television System (**N**ever **T**he **S**ame **C**olour):

Sync Level -40 IRE, -285.7 mV

Blanking level 0 IRE

Reference black 7.5 IRE, 53.57 mV

Reference white +100 IRE, 714.3 mV

Peak level 120 IRE	20.0 IRE

**B/G-PAL** - Phase Alternating Line :

Sync Level -43 IRE, -300 mV

Blanking level	0 IRE

Reference black	0 IRE

Reference white	+100 IRE, 700 mV

Peak level	133 IRE	21.5 IRE

**SECAM**

Sync Level -43 IRE

Blanking level 0 IRE

Reference black 0 IRE

Reference white +100 IRE	130 IRE

Peak level N/A

# Chroma Phase

Chroma Phase issues are ware video frame information and colour information do not align correctly this can cause numerous issues notably red/black blotchy high contrast effects.

`--recheck_phase` Is notably one of the most useful advanced decoding commands allowing recovery of degraded or when junctions/bad edits/rewrites causes the chroma phase information to get lost, this command checks the chroma phase on every field.

# Chroma Gain

One of the most flexible post controls, as the files are Y/C separated standard exports can be used or adjusted the gain range is

# Sharpness

`-sl`	Sharpness Level	0-100 Value sets the level of visual sharpness just like on your standard TBC or Video Monitor.
