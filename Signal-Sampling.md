# FM RF Archival 


<img src="assets/images/Signal-Examples/Signals-Path-Of-Decode-2.png"  width="1000" height="">


# Analog To Digital


<img src="assets/images/Signal-Examples/Analog-to-Digital-Converters-Sample-Rate.png"  width="800" height="">

Digital sampling is a simple concept, your taking wave of voltage information and giving it a high/low value so a 1 or 0 to map the signal into a waveform, higher the sampling more accurate the wave is to a point of 1:1 digital replica. 

Detail level per each simple is defined by bit depth so 8-bit means 256 values of information per each sample thinkable in terms of steps of detail and 10-bit means 1024 values. 

Bandwidth or sampling speed the amount of information an ADC can accept and convert to useful information is defined by sample rate in SPS or MSPS normally `samples per second` and `million samples per second` respectively.


## Lines, Fields & Frames


Below is the Munday Demo Tape [Google Drive](https://drive.google.com/open?id=1Y5xS2M14CKKi2ryjYQXBi9uGVKJ9C52b&usp=drive_fs) / [Internet Archive](https://archive.org/details/vhs-decode-munday-demo-tape-2022) loaded into an audio DAW [OcentAudio](https://www.ocenaudio.com/).

Highlighted is a "frame" of signal information made by 2 separate fields:

<img src="assets/images/Signal-Examples/ocenaudio_vhs_rf_fields.png"  width="500" height="">


Highlighted is a "line" of signal information:

<img src="assets/images/Signal-Examples/ocenaudio_vhs_rf_lines.png"  width="500" height="">


With cutting it down to just 2 fields, inside the DAW you can decode a single frame of information from the exported FLAC file:

<img src="assets/images/Signal-Examples/ocenaudio_vhs_rf_whole_frame_2_fields_split_view.png"  width="800" height="">


# Nyquist Sampling


1mhz = 2msps of minimum sampling so a 2:1 ratio

Less is worse more is better. 

The best layman's example of this is HiFi 20hz to 20khz (Witch is around the average human hearing range) CD audio is digital 44.1khz just over 2:1 sampling, so 48khz covers the entire range of human speech, ware as 192khz would cover a large array of multiple sound information points like a orchestra.

* kHz is 1000hz
* mHz is a million Hz
* MSPS is a million samples per second

Oversampling is just the practice of capturing far more information than the potential of the source information, this just wastes space in simple terms and is always the preference to undersamping ware signal information is lost. 


# 4fsc


Four times the frequency of SC (sub-carrier).

The digital sampling rate of a composite video signal with respect to the sub-carrier frequency of an NTSC or PAL analogue video signal.

The 4fsc frequency sample rate is defined based off full spec composite


### NTSC (SMPTE 244M)


<img src="assets/images/example-media/Full-Frame-Exports/VHS-AC3-Full-Frame-4fsc-NTSC.png"  width="500" height="">

FPS: 29.97

14.31818182 MHz (4x 3.579545455 Mhz)

Full Signal Frame: 910x525

Active Picture Area: 720x486 & 720x480


### PAL (EBU 3280)


<img src="assets/images/example-media/Full-Frame-Exports/SVHS-Colourbars-Full-Frame-4fsc-PAL.png"  width="500" height="">

FPS: 25

17.734475 MHz (4x 4.43361875 Mhz)

Full Signal Frame: 1135x625

Active Picture Area: 720x576


# Sub-Carrier


A subcarrier is a sideband of a radio frequency carrier wave, which is modulated to send additional information.

Examples include the provision of colour in a black and white television system or the provision of stereo in a monophonic radio broadcast. There is no physical difference between a carrier and a subcarrier; the "sub" implies that it has been derived from a carrier, which has been amplitude modulated by a steady signal and has a constant frequency relation to it.

In simple terms, let's say you have a 5mhz signal, inside this you have audio at 1.2mhz for left and 1.8mhz for right 2.2mhz has a timecode signal and 4.5mhz has the video signal all these signals are modulated

Some good real world examples are the HiFi carrier positions on common videotape formats. 


### VHS HiFi


Left 1.3Mhz / Right 1.7mhz


### Video8 & High8 HiFi


Left 1.5Mhz / Right 1.7Mhz


### Beta HiFi


Left is 1.38Mhz A head & 1.53Mhz B head

Right is 1.68Mhz A head & 1.83Mhz B head


# Good Book Exurbs


Exurbs From Digital Video and HD Algorithms and Interfaces 2nd Edition (By Charles Poynton 2012-02-07)

Pages 162 to 180

The following pages give a clear explanation of what 4fsc, S-Video, and Chroma Sampling are, witch are the core surface concepts to understand the processing chain of software tape decoding and how analogue is presented in the digital domain.


## 4fsc


Four times the frequency of subcarrier, this is normally based off the composite signal standard for PAL/NTSC.

The 4fsc frequency sample rate is typically:

14.3 MHz (28.6 MSPS) in NTSC.

17.7 MHz (35.4 MSPS) in PAL.

In simple terms the same system used for D2/D3 tape.


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/docs/Book-Extracts/Poynton/Book-02/Page-171.png" width="600" height="">

> Page 171


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/docs/Book-Extracts/Poynton/Book-02/Page-172.png" width="600" height="">

> Page 172


# Page End


- [Technical Breakdowns](Technical-Breakdowns)
- [Acronyms Guide](Acronyms-Guide)