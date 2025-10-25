# Advanced RF Analysis


## Studys & Writeup's


- [Rene Wolf - VHS-decode vs Signal degradation](https://gitlab.com/wolfre/vhs-decode-vs-signal-degradation/-/blob/main/README.md?ref_type=heads) - Nov 2023


## Reading RF Waveforms


The cool thing you can do with full RF captures is taking advantage of any SDR or Audio Processing tools on the market for inspecting the waveform.


## Import Data


Import -> RAW Data

Byte Order -> Little Eiden

Sample Rate -> 

4000000 DdD/MISRC 40MHz/16-bit (10-bits padded to 16-bits)

4000000 Clockgen  40MHz/8-bit

2860000 CXADC     28.6 MHz/8-bit


### Legacy CXADC Modes:


3580000 cxadc3 35.8 MHz/8-bit

1430000 10cxadc 14.3 MHz/16-bit

1790000 10cxadc3 17.9 MHz/16-bit


## Example of a frame of VHS


<img src="assets/images/Signal-Examples/ocenaudio_vhs_rf_whole_frame_2_fields.png" width="1000" height="">


## Ocenaudio


[Download](https://www.ocenaudio.com/download)

Cross Platform & Free replacement for similar viewing to adobe audition.


## Adobe Audition 



View -> Show Spectral Frequency Display (Shift+D)

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/RF-Analysis/Adobe_Audition_Main_Window.png" width="600" height="">


# Inspect Data


Then you can use normal visual inspection to determine if it's signal is too low or too high.

It's recommended to use 8/16bit FLAC compressed or uncompressed 8/16bit captures for this task and set your cache directory to a location with enough space or you will possibly zero-fill a drive.


## Audacity


[Download](https://www.audacityteam.org/download/)

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/RF-Analysis/Audacity_Main_Window.png" width="800" height="">

Right-click on the left-hand side to change settings and enable the spectrograph.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/RF-Analysis/Audacity_Spectogram_Settings.png" width="800" height="">

You can change the settings according to the sample rate used for the capture.


# ld-analyse


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Post-Processing/ld-analyse-line-ossiliscope-2022-11-30-08-27-47.png" width="800" height="">

ld-analyse allows you to view the values of your `.json` metadata file with visually assisted graphing.

Black SNR (Signal To Noise Ratio) is your basic quality indicator. 

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Post-Processing/LD-Analyse-Black-SNR-202-11-13-18-46-18.png" width="800" height="">

`40-50 dB` - Great Signal

`30-40 dB` - Good Signal

`20-30 dB` - Weak Signal


`10-20 dB` - Poor Signal 


# Page End