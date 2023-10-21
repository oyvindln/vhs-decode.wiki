# Analog Conventional Capture & Digitisation Guide


Alongside standard FM RF capture today conventional capture still has its uses for reference and live or same day turnaround use.

Its always first a good idea to give [The Acronyms Guide](Acronyms-Guide) a read.


## Digital Tape Guide 


If you have the following tape formats:

`MiniDV`, `Digital8`, `DV`, `HDV`, `DVC`, `DVCPro`, `DVCPro50`, `Digital BetaCam`, `BetaCam SX`, `MPEG IMX`, `HDCAM`, `HDCAM SR`, `D1`, `D2`, `D3`, `D5` or even `XDCAM Optical`.

This guide does not apply, go read [The Digital Tape Guide](https://github.com/oyvindln/vhs-decode/wiki/Digital-Tape-Guide).


# Basic Terms


ADC - Analog To Digital Converter (AD)

DAC - Digital to Analog Converter (DA)

Baseband - Composite Video & Linear Audio 



# First Things First - Basic Theory


Digitisation is something that has a lot of false information attached to it so lets start with the first and most basic thing, everything goes though an AD/ADC Analog to Digital converter one for video and one for each audio channel.

Analog in digital stream out is all ADC's do, how that data is formatted and handled is the only difference between an conventional and direct RF capture in technological terms.

Lets have a look at the modern [Analog Devices ADV7842](https://www.analog.com/en/products/adv7842.html) a perfect example of a current era ADC chip for real-time digitisation.

<img src="assets/images/graphics/ADV7842-Block-Diagram.PNG" width="400" height="">

So what does this chip actually do?

- Digitises analogue video signals 
- Time Base Corrects the signal
- Frame Store & Synchroniser to TV System standards

The ADC runs at 12-bit 170mhz so very over sampled 


## Workflow Basics 


VCR/VTR --> Baseband --> S-Video/Composite Video & LTC/RCA/TRS Audio Output --> ADC --> Uncompressed YUV Video Stream --> Save Stream to Interlaced Video File --> Quality Control --> Deinterlacing --> Encode Masters --> Encode Distro Files.

With a magewell/bright eyes unit etc you only have 1 external ADC in the chain but with any signal stabilisation or "TBC" in line your adding an AD-DA stage.  


## Harry's Reference Setup - 2023


Example being VHS/SVHS an single VCR.

VCR CVBS/S-Video --> DMR-ES10 S-Video --> Sony PVM / Blackmagic SDI (ADV7842) --> Desktop SDI Card --> Uncompressed V210 --> FFV1 10/8-bit 4:2:2

PCM Audio is always kept FLAC compressed unless required to be PCM for support

VCR --> RF Tap --> FM RF Video --> DomesDayDuplicator USB 3.0 --> 10-bit packed 40msps RF File --> VHS-Decode

VCR --> RF Tap --> FM RF HiFi --> USB 2.0 RTLSDR --> Realtime RF Stream --> GNURadio --> Live Playback 1 sec delay / 48khz 24-bit FLAC Audio File / 8msps 8-bit FM RF file --> HiFi-Decode


## Software 


`What about OBS Studio? - NO It does not support interlaced encoding!`

VirtualDub2 - Capture / Tinkering 

FFmpeg - Encoding & Re-Muxing (And Capture)

Blackmagic/AJA - Stock apps V210/PCM capture.

V-Record - If you want to actually deploy Blackmagic hardware for production use you need this.

StaxRip - Post Processing, De-Interlacing easy use of Avisynth & Vapoursynth processing filters.



# Basics of Capture "Devices"


## Interfaces


Interfaces Digital: `HDMI`, `SDI`, `PCIe`, `USB 2.0`, `USB 3.0`, `FireWire` 

Interfaces Analog: `Composite` / `S-Video` (Physical Connectors are `RCA`, `BNC`, `Mini-DIN 4-pin`)

Interfaces Duel:  `Component`, `RGB` (Can Carry upto 1920x1080 interlaced or progressive)

If you do not have a desktop only a phone/tablet you can use `USB OTG` and there is many FFmpeg apps that will capture/encode YUV2 streams to video files, a decent android phone from the last 4-6 years can work in most cases, but this is more a tinkering and only option method considering how common standard laptops and desktops are.

**What do I use on what format!!!???**

VHS/SVHS - S-Video 

Video8/Hi8 - S-Video 

(DV25 via FireWire from Digital8 units gets you time/date metadata and PCM audio but compression artefacts on video!)

BetaMax - Composite

SMPTE 1" C/B - Composite 

LaserDisc - Composite 

MSUE/HDVS LaserDisc - Component


## Displays 


CRT Monitors / LCD / OLED / QLED Monitors

CRT Displays / LCD / OLED / QLED Displays 

**What's the real world difference?**

`0-255 Black Level "Full Levels"` - PC 

`16-255 Black Level "Video Levels` - Monitor

CRT/Plasma Displays - Native Interlaced (Newer its all going though multirole IC's)

CRT/LCD Monitors - Native Progressive (Some exceptions in the higher end/pro market models)

Digital era units will have re-fined de-interlaces there is no modern TV that does not support interlaced natively, likewise there is near no PC displays that support interlaced natively outside of video production monitors.


## Signal Handling


S-Video/Composite to YUV 

HDMI/SDI to YUV

Component to YUV

Anything to MJPEG (don't touch it, don't look at it, don't think about it)


## Colour 


YCbCr - YUV

R’G’B’ - RED / Green / Blue

Y’CBCR (in digital systems)

Y’PBPR (in analogue systems)


# Resolutions, Containers & Codecs


Conventional Capture only covers the "active picture area" in most cases **you lose all useful VBI data** however some DVD recorders and older broadcast capture devices include the VBI space.

[VITC Timecode](VITC-SMPTE-Timecode) is common on SVHS.

[Teletext](Teletext) & [XDS Data](VIDEO-ID-VBI-IEC-61880) is common on TV Airing recordings. 

<img src="assets/ld-analyse-rev7/ld-analyse_Annotated_video_areas.png" width="600" height="">


## Resolutions 


| Common Name | Actual Standard | Sampling Resolution Used | Frame Rate                         | Field Rate | 
|-------------|-----------------|--------------------------|------------------------------------|------------|
| PAL         | 625i25          | 720x576                  | 25fps                              | 50i        |
| NTSC        | 525i29.97       | 720x480 & 720x488        | 29.97fps                           | 59.94i     |


`720x605 IMX` & `720x512 IMX` - Includes the VBI area.


There is also NTSC-J, SECAM, MESECAM but in terms of ingest with "Conventional" methods they just fall under NTSC/PAL frame rates there is nothing of note past the black level differences with NTSC-J, SECAM did not really exist outside of France but might pop up, all PAL decks from the 90s support NTSC/SECAM/PAL pretty much. 


## Containers 


These fall into 2 types header dependent & non header dependent

`What's the difference?` 

Header Non-Dependent can never 100% break from a single byte of data corruption or power loss etc.

Header Dependent will just be broken and waste your lifespan trying to recover it, NEVER EVER store masters in such these container formats, they should only be used for legacy support in the 2020s.

`.MP4`/`.MOV`/`.DV`/`.M2TS`  - Header Dependent

`.MKV`/`.AVI` - Header Non-Dependent

`.wave` / `.wav` / `.flac` / `.oga` - Audio Containers 


## Codecs 


Capture Lossless Compressed or Uncompressed then encoding to lossless compressed is the only practical way to go, storage is very cheep if you don't know what [shucking](https://nascompares.com/guide/hard-drive-and-ssd-shucking-master-list-of-which-drives-are-in-which-usb-drive-2023/) is or [LTO tapes](Media-Archival-Guide) your really out of touch with the last 20 years of storage development.


Lossy / Visually Lossless / Lossless Uncompressed / Lossless Compressed

`AVC/H.264` / `HEVC/H.256` - Lossy 

`DVCPro50` / `ProRes HQ` - Visually Lossless (at normal viewing distances from displays*)

`V210/YUV` / `R410/RGB` - Lossless/Uncompressed 4:2:2 Sampling

`FFV1` / `ProRes 4444XQ` - Lossless Compressed 


Audio you have `PCM` Uncompressed and Lossless Compressed `FLAC` simple as really.

You have great codecs like `OPUS` today for lossy/streaming use but should only be used for minimum possible file sizes for delivery files PCM/FLAC are defacto standards today support wise.


# Off-Shelf Capture Hardware 


This falls into 3 category's USB, PCIe, SDI

USB we have the GV2-USB a great YUV capturing device, there is a few on the market that have wide input range IC's i.e no external stabilisation is typically required, there is also the Magewell AIO unit.

SDI route, Blackmagic Analogue to SDI is the cheapest but AJA also has options, alongside Brighteyes 75 units being the best.

This route allows you to use dedicated recorders or anything you can give an SDI interface (there is USB to SDI devices from magewell for example)

PCIe route, AJA Kona, Blackmagic Intensity, Magewell AIO - If your going this route get an  


# TBC - Time Base Correction


There is a lot of bullshit about "line" / "frame" / "field" stuff

The reality is all external TBC has to use what the VCR initially de-modulated the FM RF to a baseband signal.

There is 6 Types of "time base correctors" 

- Software Defined (i.e vhs-decode/ld-decode/cvbs-decode etc)
- Desktop (Multirole IC's)
- Internal Card (think 4U rackmount decks)
- Rackmount (1U dedicated units)
- Multirole IC 
- Modern Multirole IC


## Software Defined 


Capture the raw FM RF signal off test points after tracking and amplification add more amplification if need be.

But otherwise this is direct cuts out all variables but `Head Condition`, `Power Supply Condition`, `Amplification IC/Board Condition` which drastically affect any method if something is too far out of spec.

Analog directly to Digital not to Baseband processed in digital back to baseband then back to digital to file more Analog to Digital steps you add the more loss you add its basic physics signals are still electrons.

Software corrects the raw video signal and detects dropouts, software corrects for dropouts afterwards, and FM RF files are smaller then FFV1 which is the most effective lossless codec currently available.


## Desktop 


These are mostly dead and gone outside of SDI units such as Magewell/BrightEye 75 units.

Why? They cost far too much due to price fixing over value rackets started by DigitalFAQ in the 2000s and have high fail rates. 


## Rackmount 


This is TBC units that use the standard rack rail system of `U` units and they are almost always `1U` in size and use all though hole parts, so anyone with a service manual, soldering station, and a day can replace all the capacitors and resistors or physical control potentiometers or pots that control level settings.

At this point you are talking 300USD+ smart buying +- 20-100USD shipping these are heavy stamped steal panel units and weigh as much as your standard 1U server if not slightly shorter.


## Modern Multirole IC - The Reality


All modern last gen units with TBC are based around the [Analog Devices ADV7842](https://www.analog.com/en/products/adv7842.html) if you read the first page of the datasheet then the advertised specs of products anyone can put 2+2 together.

[Blackmagic Analog to SDI](https://www.blackmagicdesign.com/uk/products/miniconverters/models) - ADV7842 (TBC Not Enabled)

Not to be confused with `SDI to Analog` and `4K SDI to Analog` but these are not to be dismissed either.

Magewell Pro Capture AIO [PCIe](https://www.magewell.com/products/pro-capture-aio) & [USB3.0](https://www.magewell.com/products/usb-capture-aio) versions - ADV7842 (TBC Enabled) (NTSC 3D Comb Enabled)

[Ensemble Designs BrightEye 75](https://www.bhphotovideo.com/c/product/519419-REG/Ensemble_Designs_BE75_BrightEye_75_HD_SD_Analog_to_Digital.html) - ADV7842 (TBC Enabled) (NTSC 3D Comb Enabled)

AJA D2A - ADV7842 (TBC Not Tested) (NTSC 3D Comb Enabled)


### Multirole IC 


Okay this covers a lot 

DVD Player TBCs

Panasonic DMR-ES10 & DMR-ES15 are the 2 most well known in PAL land


## Mastering to Optical


DVD should be discouraged, Blu-Ray supports higher bitrates and interlaced files up to 38mbps near visually transparent for TV playback at reasonable viewing distances 

This is all contained in the DVD & Blu-Ray Mastering Guide


## End of Page 


Sub Page [Sony 8mm Formats](Sony-8mm-Formats)

Next Page [Media Archival Guide](Media-Archival-Guide)