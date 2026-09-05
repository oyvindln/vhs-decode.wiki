# The Tap List 


This list contains a large library of images and details on "RF Taps" community members have done to get signals out of there VCRs, VTRs, Camcorders & Open-Reel systems for FM RF capture.

Varying from probes to more permanent BNC installs the current recommended setup is:

`Test Point` --> `ADA4857 Amp` --> `BNC Bulkhead` --> `Capture Device`


## You can help expand this list!


Via posting your VCR setup in the, [r/vhsdecode](https://www.reddit.com/r/vhsdecode/) subreddit or via emailing harry@opcomedia.com directly it will be collected and added to the list. 


## Notes 


> [!IMPORTANT]  
> For step by step instructions and general guidance on RF Tapping please read the [Hardware Installation Guide](https://github.com/oyvindln/vhs-decode/wiki/Hardware-Installation-Guide).


There are 4 types of RF taps you will observe:

- Test Point + Capacitor on a Bar/Floating-Bar/Poll/Hook Type Points.

- 2.54mm Header to DuPont Connector used on most Sony VCRs. [Best Example](#sony-slv-677hf)

- Jig-Hookup for some camcorders Video8/Hi8/Digital8 there is a 0.5mm pitch (16/18/20 Pin) ribbon cable slot as observed with the [Sony DCR-TRV840](#sony-digital8-dcr-trv840-video8--Hi8-ntsc) camcorder.

- Direct Head Amplifier Tap see Panasonic [NV-HS1000](#panasonic-nv-hs1000), [NV-HS950B](#panasonic-nv-hs950b) & [AG-7150](#panasonic-ag-7150) for examples for this.


## Index 

- [Open Reel Formats](#open-reel-formats)
    - [EIAJ 1 & 2](#eiaj-12)

- [Colour-Under Formats](#consumer-colour-under-formats)
   -  [VHS / SVHS](#vhs--svhs-decks)
   -  [Umatic](#umatic-decks)
   -  [BetaMax](#betamax-decks)
   -  [Sony 8mm](#sony-8mm)
       - [Video8](#video-8)
       - [HI8](#hi8)

- [Broadcast Formats](#broadcast-formats)
   - [Umatic](#umatic-decks)
   - [Umatic SP](#umatic-decks)
   - [SMPTE 1" Type C](#smpte-1-type-c-decks)
   - [SMPTE 1" Type B](#smpte-1-type-b-decks)
   - [BetaCam](#betacam-decks)
   - [BetaCam SP](#betacam-sp-decks)


# Colour-Under Formats


# VHS & SVHS Decks


## Panasonic NV-HS950B


K-Mech S-VHS HiFi VCR 90s era


> [!NOTE]  
> The head amplification board may have cracked solder joints even if serviced the amplification module & shielding should be removed for inspection & properly reflowed with flux and 99% Isopropanol brushing clean the area if cracked like in the images.


4 Philips screws on the sides pull outwards and lift from the back sides, metal is stamped so be careful not to slice fingers by sliding them across the edge.

<img src="assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-7RM3-2022.10.12-01.49.36.JPG" width="800" height="">

<img src="assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.16.52.JPG" width="530" height=""><img src="assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.19.30.JPG" width="400" height="">

<img src="assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-7RM3-2022.10.12-01.58.34.JPG" width="500" height="">

Standard test point tap this can fit a 25v 10uf cap nicely inside the removable TBC module easy access to a solder-able surface for grounding, then thread RG178 cable through the plastic mounting gap to a BNC.


### Direct Head Amplifier Tap Example 01


> [!NOTE]  
> This is a direct tap testing deck, you do not need to directly tap the head amplifiers but if you do it will require a capacitor added in-line, and the pin wedge method will be easier.

<img src="assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-7RM3-2021.11.26-06.53.37_Inked.jpg" width="600" height="">

1.  Head Amplifier Board (Green Connector) Pin 10 Direct RF C (Tested Working VHS issues with SVHS) (Pin 11 does not work)

2.  Head Amplifier Board (Green Connector) Pin 16 Direct Audio RF

Requires a 10uf capacitor in-line for SVHS RF captures on direct taps the signal is just too low otherwise.

03. Test Point TL3001 RF-C (VIDEO ENVE) Requires 10uf cap. (VHS/SVHS Work)

04. Test Point TP2001 RF Head Switching (H.SW)

5.  Test Point TW4502 HiFi RF (Bottom Left Side)

6.  Test Point TWGND Ground next to HiFi RF


## Panasonic NV-HS1000


K-Mech, the easiest tap point is the head amplifier, removal of the mainboard is ideal for adding BNCs for RF taps, but is quite a tight case.


### Direct Head Amplifier Tap Example 02


<img src="assets/images/vhs/Panasonic-NV-HS1000/Panasonic-NV-HS1000_head-amp-mod_2.jpg" width="400" height="">

<img src="assets/images/vhs/Panasonic-NV-HS1000/Panasonic-NV-HS1000_head-amp-mod_0.jpg" width="400" height="">


From left to right:

1.  Pin 4 is HiFi Audio RF

2.  Pin 13 is Video RF

The pin tap method wedges the capacitor negative leg between the ribbon cable and the board connector, 3.3uf electrolytic tested and working well.


## Panasonic AG-1980P


<img src="assets/images/vhs/Panasonic-AG-1980P/Panasonic-AG1980P-Front.jpg" width="800" height="">

[User Manual](assets/images/vhs/Panasonic-AG-1980P/Panasonic_AG1980P_User_Manual.pdf) / [Service Manual](assets/images/vhs/Panasonic-AG-1980P/Panasonic_AG1980P_Service_Manual.pdf)

1. TP1 ENV - Video RF
2. Pin 4 of P4812 or Pin 16 of P4806 - HiFi RF 

> [!WARNING]  
> Due to the RF levels on this VCR, an [ADA4857 amplifier](Amplifier-Setup-Guide) is considered mandatory for archival grade results. 

<img src="assets/images/vhs/Panasonic-AG-1980P/Panasonic-AG1980P_main_board_tap_points.jpg" width="450" height="">

<img src="assets/images/vhs/Panasonic-AG-1980P/Panasonic-AG1980P_PXL_20230303_012149085.jpg" width="400" height="">


The AG1980P also has a dedicated head amplifier module that can be RF tapped directly, like most "AG" line prosumer Panasonic decks such as NV-HS1000 and AG-4700


<img src="assets/images/vhs/Panasonic-AG-1980P/head_amp_tap_points_marked..jpg" width="500" height="">


<img src="assets/images/vhs/Panasonic-AG-1980P/Panasonic-AG1980P-Back.jpg" width="800" height="">



## Panasonic AG-5700


01. TP3301 ENV Test point on top of main PCB (which is RF C from head amp via 0.01 uf capacitor) - tested ok with DDD

02. todo: hi-fi


## SANYO VHR-VT221A / NZ 


(Made by Orion?)

01. TP4002 Video Envelope

02. TP4001 Head Switching Pulse


## Samsung-SV623F


Samsung made VCR Range late 90s and on (including early 2000s and later Sony)

<img src="assets/images/vhs/Samsung-SV623F/samsung_SV623F_mech_out.JPG" width="800" height="">


Test points on Samsun SV-6213 with mechanical mechanism removed

Test points are typically wires with a hole underneath on the left side of the mechanism.

With the Domesday duplicator at least, it seems the test point ground doesn't work very well. So far I got the best result by connecting to the vcr mechanism chassis rather than the test point ground and putting a 0.1 uf film capacitor between the env wire and wire for capturing. May still need some more adjustments to work optimally but not sure.

1.  TP301 ENV - Video RF

2.  TP302 A-Out Audio Baseband

3.  TP303 V-Out Composite Video

4.  TP602 HD SW - Head Switching Signal

5.  TP601 CTL - Control Track Signals

6.  W022 GND - Grounding

HiFi RF Capture is not possible, due to the modern IC used.


## Sony SLV-SE60


Sony late 90s/early 2000s

<img src="assets/images/vhs/Sony-SLV-SE60/Sony-SLV-SE60_Vcr_Test_Point.jpg" width="500" height="">

Test points on connector with shielding around it behind head drum (CN262)

1.  PB RF - Video RF
2.  RF SWP - Head switching signal
3.  GND - Ground
4.  CTL - Control track signal
5.  AV ADJ - Pin used to activate head switch point adjustment

Separate 2-pin connector for FM audio right of mechanism (CN341 on SLV-SE60 and similar, C362 on SLV-SE800 and related, may be different on others)

<img src="assets/images/vhs/Sony-SLV-SE60/Sony-SLV-SE60_IMG_2991.jpg" width="500" height="">

01. GND
02. HF ADJ - Audio FM (Needs test)

DuPont Connector RF Tap [Female Cable Link](https://www.amazon.com/dp/B09VB9TS89/) [Male Cable Link](https://www.amazon.com/dp/B09VBC7611/)


## Notes


For the PAL variants at least, it seems these often have some capacitors in the power supply go bad, which can cause interference on image on normal playback, and failure to turn on depending on which ones are bad.


## Sony SLV-677HF


<img src="assets/images/vhs/Sony-SLV-677HF/Sony-SLV-677HF-Dupont-Tap-Croped-Papapishu3230.jpg" width="500" height="">


DuPont Connector RF Tap [Female Cable Link](https://www.amazon.com/dp/B09VB9TS89/) [Male Cable Link](https://www.amazon.com/dp/B09VBC7611/)

1.  REC CUR (Current)
2.  PB RF - Video RF
3.  RF SWP - Head switching signal
4.  GND - Ground

<img src="assets/images/vhs/Sony-SLV-677HF/Sony-SLV-677HF-Dupont-Tap-Close-Up-Papapishu3230.jpg" width="300" height="">


## Sony SVO-2100


<img src="assets/images/vhs/Sony-SVO-2100/Sony-SVO2100-Front.jpg" width="600" height="">

Top Board, Floating Bar Type Test Point 

Mainboard Tap

J1261 ENV (Video RF)

J1264 GND (Ground)

Direct Head Amp Tap (Tested)


TP182 - Video RF 

Shield - Ground


<img src="assets/images/vhs/Sony-SVO-2100/IMG_8228.jpg" width="300" height="">

<img src="assets/images/vhs/Sony-SVO-2100/IMG_8245.jpg" width="400" height="">

<img src="assets/images/vhs/Sony-SVO-2100/IMG_8237.jpg" width="400" height="">

<img src="assets/images/vhs/Sony-SVO-2100/Sony-SVO2100-Mainboard-Underside-View.jpg" width="400" height="">

<img src="assets/images/vhs/Sony-SVO-2100/Sony-SVO2100-Mainboard-Underside-View-ENV.jpg" width="400" height="">




## Sony SVO-5800


Head Amplifier board right to left order (based off expansion probe board)

1. AFM PB RF 
2. Video CH-1 REC Current
3. Video CH-2 REC Current
4. Video PB RF Output
5. RF Switching Pulse
6. Ground

<img src="assets/images/vhs/Sony-SVO-5800/Sony-SVO-5800-Head-Amp-2023.02.01_19.19.16.45.42.jpg" width="400" height="">


## Sony SLV-E730


<img src="assets/images/vhs/Sony-SLV-E730/Sony_SLV-E730_IMG_3328.jpg" width="400" height="">

<img src="assets/images/vhs/Sony-SLV-E730/Sony_SLV-E730_IMG_3332.jpg" width="400" height="">

<img src="assets/images/vhs/Sony-SLV-E730/Sony_SLV-E730_IMG_3334.jpg" width="300" height="">


## Samsung SV-DVD (1E) line (DVD/VHS Combo Decks)


They have a dedicated header of test points called TP01

01. V. Out - Composite Video
02. A. Out - Baseband Audio Out
03. V. ENV - Video RF
04. H' D SW - Head Switching Signals
05. CTL - Control Signals
06. GND - Ground Pin

HiFi RF Capture is not possible, due to the modern IC used.


## Bush VCR925NSIL (Orion-made)


Test Points are left-hand side of the mainboard, using a floating bar style next to the TV pack.

01. HiFi - HiFi RF
02. H.SW - Head Switching Signals
03. V. ENV - Video RF (Requires cap 10uf & 100uf tested)
04. Service (Unknown Need to Check Service Manual)


<img src="assets/images/vhs/Bush-VCR925NSIL/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.24.38.jpg" width="400" height="">

<img src="assets/images/vhs/Bush-VCR925NSIL/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.25.06.jpg" width="400" height="">

Deck With mechanical and Fused IEC14 & BNC Bulkhead Mods

<img src="assets/images/vhs/Bush-VCR925NSIL/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.19.15.jpg" width="400" height="">


## Thomson VP-4650


pal/secam/ntsc Thomson vp-4650

01. PB_YC (PB On Board Label)


## Panasonic AG-MD830


<img src="assets/images/vhs/Panasonic-AG-MD830/Panasonic-AG-MD830-Overview-Sony-ILCE-7RM3-2022.10.12-19.04.01.JPG"  width="500" height="">

1.  Video PB TP6 (Test)
2.  HiFi - Currently Unknown

Due to the removable back service panel easy bulkhead space for BNC's.


## Panasonic AG-7150


Professional 3U Rackmount Player

Due to the removable back service panel easy bulkhead space for BNC's.

<img src="assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150-Overview-Sony-ILCE-7RM3-2022.10.12-19.02.32.JPG" width="600" height="">

1.  Video board 1, TP4 ENV - Video RF (works with and without caps good signal) 

2.  HiFi - Audio board A2 TP707 (TP4707 In manual) underneath plastic retaining clamp.

<img src="assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150_Backplate_Sony_ILCE-7RM3_2024.05.15_22.01.45.jpg" width="600" height="">

> 3D Printed Plate holding 2 standard BNC bulkheads.

### Direct Head Amp Tap 


Ideal for this deck due to wide space to deploy an ADA amplifier with SMA connectors.

<img src="assets/images/vhs/Panasonic-AG-7150/Rene_Wolf/Cropped_IMG_20240414_110141.jpg" width="400" height="">


### Test Point Tap 


<img src="assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150-RF-Tapped-Cable-Routing-Sony-ILCE-7RM3-2022.10.13-00.59.02.JPG" width="400" height="">

<img src="assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150-Video-board-1-RF-Tapped-10uf-Sony-ILCE-7RM3-2022.10.12-22.06.06.JPG" width="400" height="">



## Panasonic AG-5260 (Compact K-Mech)


[User Manual](assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-User-Manual.pdf) / [Service Manual](assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Service-Manual.pdf)

Most test points are accessible on the top board or underside of the board which flips out to the side, 10uf cap on Video test point clean and stable both RF and conventional, good S-VHS LP playback.

The RF Points can be accessed via the top or underside, you can also adjust the head switching position with ease during playback on this unit.

1.  Video ENV TP1 (Top, the front side of the unit) 

2.  HiFi ENV TP5 (Top, the back side of the unit) (Filtered Output Not Usable)


<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Sony_ILCE-7RM3_2023.12.12_06.18.10.jpg" width="800" height="">

<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Sony_ILCE-7RM3_2023.12.12_06.23.37.jpg" width="800" height="">

<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Sony_ILCE-7RM3_2023.12.12_06.15.47.jpg" width="500" height="">


Direct Head Amp Taps are needed for full hifi, this allows this deck to do HiFi RF + Linear as audio output is selectable on the front panel.


<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Service-Manual-Head-Amp-Noted.PNG" width="500" height="">

<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260-Sony_ILCE-7RM3_2023.12.06_00.37.25.jpg" width="450" height=""><img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260_2023-12-06_16-32-33.jpg" width="450" height="">

With the bottom of the shield corner being cut off there is enough space for RG178/RG316 routed out the testing cut out of the main PCB.

### Audio Control

HiFi Output

<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260_2023-12-12_06-50-22_HiFi-Stereo.jpg" width="300" height="">

Linear Only Output

<img src="assets/images/vhs/Panasonic-AG-5620/Panasonic-AG-5260_2023-12-12_06-50-22_Linear-Stereo.jpg" width="300" height="">


> [!NOTE]  
> for NV-HD/NV-SD models, the non-European and multi-system variants are sometimes closer to the next year's central Europe variant with the same number (excl letter prefix).


## Panasonic NV-HD610EC


1. RF C TP TP3001 video RF (main board)
2. RF TP4502 Hi-Fi RF (on head amp, not tested) 

<img src="assets/images/vhs/Panasonic-NV-HD610/nv_hd610 full.jpg" width="600" height="">

<img src="assets/images/vhs/Panasonic-NV-HD610/nv_hd610 video rf.jpg" width="600" height="">


## Panasonic NV-HD620EC


1. RF C TP TW3001 video RF (upper left behind luma/chroma pack when seen from the front)
2. RF - TP4502(on head amp) / TL4519 on hi-fi pack - Hi-Fi RF (don't remember which one I used)

<img src="assets/images/vhs/Panasonic-NV-HD620/nv_hd620 full.jpg" width="600" height="">

<img src="assets/images/vhs/Panasonic-NV-HD610/nv_hd610 video rf.jpg" width="600" height="">


## Panasonic NV-HD630


NV-HD630, NV-HD630B etc

Z-Mech, Mostly easily accessible test points without mech removal needed, 10uf caps recommended and tested.

Marked in order

<img src="assets/images/vhs/Panasonic-HD630/Panasonic-HD630B-Sony-ILCE-6000-2023.03.25-06.59.16.jpg"  width="600" height="">


1. TW3001 RF C - Video FM 

2. TW501 FM Mix Out - HiFi FM RF (On some decks?)

3. TW26 CVBS Out - Composite Video Output

4. TW3 CVBS Input - Composite Video Input

5. TW502 - ENVE (HiFi FM)


<img src="assets/images/vhs/Panasonic-HD630/Panasonic-NV-HD630B_ADA4857_Sony_ILCE-7RM3_2024.05.06_09.34.37.jpg"  width="600" height="">

<img src="assets/images/vhs/Panasonic-HD630/Panasonic-HD630B-Back-Ports-Sony-ILCE-7RM3-2022.10.03-01.00.27.JPG"  width="600" height="">


Ground is easily assessable via the TV pack or via pads under the HiFi tap (TW502) area.

Potless [AD8367](Amplificaiton-R&D#analogue-devices-ad8367) & the current standard [ADA4857](Amplificaiton-R&D#vhs-rf-amp-ada4857) amplifier has been tested with CX Cards & DdD and work quite well yilding 40-44 dB Black SNR.


> [!NOTE]  
> CVBS/Composite Test Point is easy to add a BNC for standard CVBS out without using SCART, the TV modulation & demodulation pack can also be removed and replaced with header pins for easy 3/5/12v power and several points for ground.

<img src="assets/images/vhs/Panasonic-HD630/Panasonic-HD630B-CVBS-Out-Sony-ILCE-7RM3-2022.10.01-18.16.26.JPG"  width="200" height="">


## Panasonic NV-J30 HQ


01. TP-3001 - Video RF

> [!NOTE]  
> No HiFi on this deck.


## Panasonic Panasonic AG-1730


Unknown Tap Points to Update

<img src="assets/images/vhs/Panasonic-AG-1730/Panasonic-AG-1730-Front.jpg"  width="400" height="">

<img src="assets/images/vhs/Panasonic-AG-1730/Panasonic-AG-1730-Back.jpg"  width="400" height="">

<img src="assets/images/vhs/Panasonic-AG-1730/Panasonic-AG-1730-Head-Amplifyer.jpg"  width="400" height="">

<img src="assets/images/vhs/Panasonic-AG-1730/Panasonic-AG-1730-Overview.jpg"  width="490" height=""><img src="assets/images/vhs/Panasonic-AG-1730/Panasonic-AG-1730-Core-Removed.jpg"  width="300" height="">



## JVC HR-S9800U


01. A.FM
02. PB.FM


## JVC JVC HR-S7500


There is enough space for 2 BNC bulkheads next to the right side of the TV Modulation back.

01. A.PB-FM TP2253 - HiFi FM 
02. PB-FM TP106 - Video FM 

<img src="assets/images/vhs/JVC-HR-S7500/JVC-HR-S7500-Overhead.jpeg"  width="400" height="">

<img src="assets/images/vhs/JVC-HR-S7500/JVC-HR-S7500-PB-FM-TP106.jpeg"  width="400" height=""><img src="assets/images/vhs/JVC-HR-S7500/JVC-HR-S7500-A.PB-FM-TP2253.jpeg"  width="400" height="">

<img src="assets/images/vhs/JVC-HR-S7500/JVC-HR-S7500-RF-Tap.jpeg"  width="400" height=""><img src="assets/images/vhs/JVC-HR-S7500/JVC-HR-S7500-BNC-On-Back.jpeg"  width="400" height="">


## JVC-BR-S622U


**Note** we have [data & dumped EPROM chips](https://drive.google.com/open?id=1pZup6UA-aphUDAUQtvUblo1P73u8qpID&authuser=harry%40opcomedia.com&usp=drive_fs) for this VCR.

<img src="assets/images/vhs/JVC-BR-S622U/JVC-BR-S622U-20230101_184514.jpg"  width="400" height=""><img src="assets/images/vhs/JVC-BR-S622U/BR-S622U-20230113_173747.jpg" width="400" height="">

<img src="assets/images/vhs/JVC-BR-S622U/JVC-BR-S622U-20230108_185306.jpg"  width="400" height="">
<img src="assets/images/vhs/JVC-BR-S622U/BR-S622U_RF_tap.jpg" width="400" height="">



## JVC BR-S800U


> [!NOTE]  
> We have [data & dumped EPROM chips](https://drive.google.com/open?id=1rzTsGS0e33lAOFoW04JKMUVgPuzAiZGZ&authuser=harry%40opcomedia.com&usp=drive_fs) for this VCR.

For hifi .01uf polymer capacitor.

For video .1uf polymer capacitor.

<img src="assets/images/vhs/JVC-BR-S800/JVC-BR-S800-20230105_191110.jpg"  width="400" height="">


<img src="assets/images/vhs/JVC-BR-S800/JVC-BR-S800-20230113_145615.jpg"  width="400" height="">
<img src="assets/images/vhs/JVC-BR-S800/JVC-BR-S800-20230113_150715.jpg"  width="400" height="">


## AKAI-VS-G245EA


TP851 - PB ENV Directly On Head Amplifier Board

<img src="assets/images/vhs/AKAI-VS-G245EA/AKAI-VS-G245EA-20230121-215039.jpg"  width="400" height="">


## LG-V280


ENV is on a flat touch test point pad, easily solder able onto. 

<img src="assets/images/vhs/LG-V280/LG-V280_IMG_20200120_152621.jpg"  width="400" height="">
<img src="assets/images/vhs/LG-V280/LG-V280_IMG_20200120_152658.jpg"  width="400" height="">


<img src="assets/images/vhs/LG-V280/LG-V280_IMG_20200120_152636.jpg"  width="400" height="">


## Samsung DVD-VR336


Test Points are off to the left side of the VCR next to the power supply shield.

Metal Chassis. 

01. TP1 - V-Out (CVBS)
02. TP2 - A-Out (HiFi??)
03. TP3 - ENV   (Video FM RF)
04. TP4 - H'D SW (Head Switching)
05. TP5 - CTL (Control Track)
06. TP6 - GND (Grounding) 

<img src="assets/images/vhs/Samsung-DVD-VR336/Samsung-DVD-VR336-2023.03.17-17.45.50.jpg" width="600" height="">

<img src="assets/images/vhs/Samsung-DVD-VR336/Samsung-DVD-VR336-2023.03.17-18.06.00.jpg" width="400" height="">


## Panasonic NV-VP30


DVD VHS Combo VCR

01. TW501 - FM Mix Out - HiFi FM

02. TW3001 - FM-ENV  - Video FM 


<img src="assets/images/vhs/Panasonic-NV-VP30/Panasonic-NV-VP30-2023.03.17-17.43.12.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-NV-VP30/Panasonic-NV-VP30-2023.03.17-17.43.18.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-NV-VP30/Video-FM-RF-Panasonic-NV-VP30-55.jpg" width="400" height="">


## Panasonic PV-7450-K


1997 era unit.

01. TP3002 - Video FM RF 

HiFi Unknown

<img src="assets/images/vhs/Panasonic-PV-7450-K/Panasonic-PV-7450-K-Video-RF-TP3002-2022.12.30_23.55.22.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-PV-7450-K/Panasonic-PV-7450-K-2022.12.30_16.07.14.jpg" width="400" height="">


## Panasonic-PV-4612S


Panasonic PV-V4612S (Tested), PV-V402, PV-V4022, PV-V4522, PV-V4612

RF Tap: TP3002 (10uf/50v)

HIFI Tap: TP4207 (10uf/50v)


<img src="assets/images/vhs/Panasonic-PV-4612S/luisvhs-4577-20230421_184110.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-PV-4612S/luisvhs-4577-20230421_183648.jpg" width="400" height="">

<img src="assets/images/vhs/Panasonic-PV-4612S/luisvhs-4577-20230421_183757.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-PV-4612S/luisvhs-4577-20230421_184130.jpg" width="400" height="">


## JVC-HR-S2912I


Video RF: TP106 PB FM 

HiFi RF: TP2253 A.PB


<img src="assets/images/vhs/JVC-HR-S2912I/SkinnyV-2739_Front_IMG_9180.jpg" width="400" height="">


<img src="assets/images/vhs/JVC-HR-S2912I/SkinnyV-2739_Back_IMG_9181.jpg" width="400" height="">


<img src="assets/images/vhs/JVC-HR-S2912I/SkinnyV-2739_Overview_IMG_8077.jpg" width="400" height="">


<img src="assets/images/vhs/JVC-HR-S2912I/SkinnyV-2739_Test_Points_IMG_8078.jpg" width="400" height="">


## Samsung-DVD-V5450


CVBS Test Point: V.OUT W326

Audio Test Point: A.OUT W325

Video FM: ENV W324

Ground: W321

<img src="assets/images/vhs/Samsung-DVD-V5450/Samsung-DVD-V5450_2023.03.30_20.16.08.jpg" width="400" height="">


<img src="assets/images/vhs/Samsung-DVD-V5450/Samsung-DVD-V5450_2023.03.30_20.59.09.jpg" width="400" height="">


## JVC-HR3800U


TP2253 A.PB.FM

TP106 PB.FM

<img src="assets/images/vhs/JVC-HR3800U/JVC-HR3800U-Overview.jpg"  width="600" height="">

<img src="assets/images/vhs/JVC-HR3800U/JVC-HR3800U-FM-Test-Points.jpg"  width="600" height="">


<img src="assets/images/vhs/JVC-HR3800U/JVC-HR3800U-Grounding.jpg"  width="600" height="">


## Panasonic AW1 


World Wide System VCR, Similar layout to NV-HS1000

<img src="assets/images/vhs/Panasonic-AW1/Panasonic-AW1-Overview.jpg"  width="600" height="">

<img src="assets/images/vhs/Panasonic-AW1/Panasonic-AW1-RF-Tap-3.jpg"  width="600" height="">


## Mitsubishi-HS-U780


SVHS / HiFi

TP3N/3 - Video RF

TP2A   - HiFI RF

<img src="assets/images/vhs/Mitsubishi-HS-U780/Mitsubishi-HS-U780-Front.png"  width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-U780/Mitsubishi-HS-U780_Back_Ports.jpg"  width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-U780/Mitsubishi-HS-U780_IMG_6933.jpg"  width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-U780/Mitsubishi-HS-U780_Test Points.jpg"  width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-U780/Mitsubishi-HS-U780_IMG_6899.jpg"  width="600" height="">


## Tevion MD 2588


VHS HQ / HiFI

DuPont Type Test Header at back of unit, vents and blank area available for BNCs

<img src="assets/images/vhs/Tevion-MD-2588/Tevion_MD_2588_Sony_XQ-BQ52_2023.07.28_15.25.39-TP.jpg"  width="400" height="">


E 5v  - JP508

P/ADJ - JP507

ENVE  - JP506

H/SW  - JP505

CTL   - JP504

GND   - JP503

Video - JP502 (CVBS Output)

Audio - JP501 (HiFi??)

SCART / RCA Outputs

<img src="assets/images/vhs/Tevion-MD-2588/Tevion_MD_2588_Sony_XQ-BQ52_2023.07.28_15.12.14.jpg"  width="600" height="">

<img src="assets/images/vhs/Tevion-MD-2588/Tevion_MD_2588_Sony_XQ-BQ52_2023.07.28_15.05.24.jpg"  width="600" height="">

<img src="assets/images/vhs/Tevion-MD-2588/Tevion_MD_2588_Sony_XQ-BQ52_2023.07.28_15.16.46.jpg"  width="600" height="">


## Loewe OC3800H 


Rebadged Panasonic HS1000

SVHS / HiFi

TP1: Video RF

<img src="assets/images/vhs/Loewe-OC3800H-Rebadged-HS1000/lowe-oc3800h-panasonic-nv-hs1000-rebranded-svhs-recorder.jpg"  width="600" height="">

<img src="assets/images/vhs/Loewe-OC3800H-Rebadged-HS1000/Loewe-OC3800H_Front_Open.jpg"  width="600" height="">

<img src="assets/images/vhs/Loewe-OC3800H-Rebadged-HS1000/Loewe-OC3800H_Back.jpg"  width="600" height="">

<img src="assets/images/vhs/Loewe-OC3800H-Rebadged-HS1000/Loewe-OC3800H_2023.08.06_08.32.02.jpg"  width="600" height="">

<img src="assets/images/vhs/Loewe-OC3800H-Rebadged-HS1000/Loewe-OC3800H_2023.08.06_08.31.58.jpg"  width="600" height="">


## Fisher FVH-P450S (Sanyo)


<img src="assets/images/vhs/Fisher-FVH-P450S/fvh-p450s.jpg"  width="600" height="">

Test points on head amplifier unit
* TP182 - Video RF
* TP183 - Head switch

Most Sanyo/Fisher decks from the early-mid-late 90s use similar setups with video rf pin test point easily accessible on the head amp unit

Audio RF does not have a separate test point


## Philips DVP3345V17


TP 310 - C-PB

J28 - Ground 

<img src="assets/images/vhs/Philips-DVP3345V17/Philips-DVP3345V17-IMG_20230829_213726222.jpg"  width="600" height="">

<img src="assets/images/vhs/Philips-DVP3345V17/Philips-DVP3345V17-IMG_20230829_213400865_cropped.png"  width="600" height="">

<img src="assets/images/vhs/Philips-DVP3345V17/Philips-DVP3345V17-IMG_20230829_213846970.png"  width="600" height="">


## Panasonic NV-FS200


<img src="assets/images/vhs/Panasonic-NV-FS200/Itewreed/nv-fs200_ada-amp_01.png" width="600" height="">

<img src="assets/images/vhs/Panasonic-NV-FS200/Itewreed/nv-fs200_ada-amp_02.png" width="600" height="">


## Panasonic NV-HV51


Video RF - TW3001


<img src="assets/images/vhs/Panasonic-NV-HV51/Panasonic-NV-HV51-Tap.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-NV-HV51/Panasonic-NV-HV51-Tap-2.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-NV-HV51/Panasonic-NV-HV51-Tap-3.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-NV-HV51/Panasonic-NV-HV51-Tap-4.jpg" width="600" height="">


## Panasonic PV-840F


Video RF - TP3002 (tested working well without cap needed)


<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8747.jpg" width="400" height="">

<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8755.jpg" width="600" height="">

<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8756.jpg" width="600" height="">

<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8758.jpg" width="600" height="">


## Samsung VR375


Floating Bar style 

TP3  - ENV (Video RF)
W216 - GND
TP1  - V-Out (CVBS)

<img src="assets/images/vhs/Samsung-VR375/IMG_8356.jpg" width="600" height="">

<img src="assets/images/vhs/Samsung-VR375/IMG_8348.jpg" width="600" height="">

<img src="assets/images/vhs/Samsung-VR375/IMG_8349.jpg" width="600" height="">

<img src="assets/images/vhs/Samsung-VR375/IMG_8357.jpg" width="600" height="">

<img src="assets/images/vhs/Samsung-VR375/IMG_8349.jpg" width="600" height="">


### Linear Audio Tap Mod

 
blue wire is C349 which is after pre-amp

red wire is before that stage

<img src="assets/images/vhs/Samsung-VR375/Linear-Tap-IMG_8799.jpg" width="600" height="">


## Mitsubishi HS-HD2000U


Top Left Test Points

TP3N - HiFi RF

TP5C1 - Video RF

<img src="assets/images/vhs/Mitsubishi-HS-HD2000U/Mitsubishi-HS-HD2000U-SM-HiFi-RF.png" width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-HD2000U/dabhdude/Bottom_left.jpeg" width="600" height="">

<img src="assets/images/vhs/Mitsubishi-HS-HD2000U/dabhdude/Top_left.jpeg" width="600" height="">


## Gradiente VS 20-3


2.54mm DuPont headder test point 

It's a Brazilian JVC rebranding. An easy RF Tap, just find the PT01 connection, then use the 1st pin as ground and the 4th pin is the RF Tap. The arrow indicates the first pin.

There are some holes on the chassis that help getting the cables out and making a better structure for the RF Tap.

<img src="assets/images/vhs/Gradiente-V20-3/Gradiente-V20-3-front-1701270623775.jpg" width="600" height="">

<img src="assets/images/vhs/Gradiente-V20-3/Gradiente-V20-3_IMG_2023.11.29_10.53.11.jpg" width="600" height="">

<img src="assets/images/vhs/Gradiente-V20-3/Gradiente-V20-3_IMG_2023.11.29_10.53.35.jpg" width="600" height="">

<img src="assets/images/vhs/Gradiente-V20-3/Gradiente-V20-3_IMG_20231128_202835.jpg" width="600" height="">


## Gradiente V-7


A brazilian possible LG/Goldstar rebranding. The linear audio is good, just as many Gradiente VCRs (like the VS 20/3 model). Tracking stability seems to be good also.

The video tap is a simple bar with enough space to do comfortable soldering. Although It could be a LG rebranding, the HiFi tap works with no need to modify the VCR. Also, It's located between 3 capacitors, so be careful! There is also a Head Switch tap.
Back/Front:

<img src="assets/images/vhs/Gradiente-V7/front.jpg" width="600" height="">
<img src="assets/images/vhs/Gradiente-V7/back.jpg" width="600" height="">

Inside view:

<img src="assets/images/vhs/Gradiente-V7/inside-view.jpg" width="600" height="">

Tap locations:

<img src="assets/images/vhs/Gradiente-V7/tap-view.jpg" width="600" height="">
<img src="assets/images/vhs/Gradiente-V7/tap-locations.jpg" width="600" height="">


## TOSHIBA VCX689


W359 / W360 Video RF

HiFi RF below 

TOSHIBA-VCX689-VC-X690-VC-X794

<img src="assets/images/vhs/TOSHIBA-VCX689-VC-X690-VC-X794/TOSHIBA-VCX689-VC-X690-VC-X794-RF-Tap.png" width="600" height="">

## Panasonic PV-840F


TP3002 for video FM RF.

<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8755.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8747.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-PV-840F/Panasonic-PV-840F-IMG_8756.jpg" width="600" height="">

Tested with 36-40db bSNR with an old and repeatedly played lady and the tramp VHS tape, no amp nor capacitor


## Panasonic PV-4522


TP3002 for video FM RF left hand side, easy to remove TV pack via de-soldering. 


<img src="assets/images/vhs/Panasonic-PV-4522/Panasonic-PV-4522-1.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-PV-4522/Panasonic-PV-4522-2.jpg" width="600" height="">
<img src="assets/images/vhs/Panasonic-PV-4522/Panasonic-PV-4522-3.jpg" width="600" height="">


## Panasonic NV-8500


Has full Video RF on "RF Out" but is not very good SNR on testing sadly

<img src="assets/images/vhs/Panasonic-NV-8500/Panasonic-NV-8500_Front.png" width="400" height="">

<img src="assets/images/vhs/Panasonic-NV-8500/Panasonic-NV-8500-Backports.png" width="400" height="">


## JVC SR MV45


Also MV40 etc 

Test points top left of mech 

PB FM - TP106 - Video RF 

A.PB FM - TP2253 - HiFi RF


<img src="assets/images/vhs/JVC-SR-MV45/JVC-SR-MV45-Overview.jpg" width="400" height="">

<img src="assets/images/vhs/JVC-SR-MV45/JVC-SR-MV45-Test-Points.jpg" width="400" height="">



## Toshiba A-SB9 Arena


5-pin 2.54mm DuPont header connector P506

Pin 4 = GND
Pin 5 = ENV / PB RF

<img src="assets/images/vhs/Toshiba-A-SB9-Arena/20240611_025310.jpg" width="400" height="">

<img src="assets/images/vhs/Toshiba-A-SB9-Arena/20240611_025609.jpg" width="400" height="">


## Sony SLV-67HF


HiFi audio is to the left of RF Video. 

HiFi audio is point 2 for ground, point 3 for RF. 

RF Video is point 3 for RF, point 4 for ground.


<img src="assets/images/vhs/Sony-SLV-678HF/slv-678HF_overview.jpg" width="400" height="">


HiFi Tap:

<img src="assets/images/vhs/Sony-SLV-678HF/slv-678hf_HiFiAudiotap.jpg" width="400" height="">


Vide RF:

<img src="assets/images/vhs/Sony-SLV-678HF/slv-678HF_videoRF.jpg" width="400" height="">


# Combo Decks


Combo Decks or Combination decks fall into 3 types in the standard 19" chassis frame.

MiniDV & VHS / Video8/H8 & VHS / DVD/BluRay & VHS 


## Sony SLV-T2000


DdD used for testing to capture the Video RF

DdD gain on the VHS part was set to maximum (8), which resulted in ~0.5 maximum amplitude (measured in Audacity)

DdD gain on the Video8 part was set to 4, which resulted in ~0.8 - 0.9 maximum amplitude (measured in Audacity)

Black SNR on old (1986 - 2000) Video8-tapes was up to 50 dB in some cases, lowest was ~44dB

100 uF electrolytic capacitor in line with the SMA-cable and did not solder it directly to the VCR

Output Impedence:

Sony SLV-T2000 VHS = 1 kOhm

Sony SLV-T2000 Video8 = 200 Ohm

For VHS Audio two pins need to be soldered to the rear of the RV-50 board. 

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_VHS_Tapping_1.jpg" width="400" height=""><img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_VHS_Tapping_2.jpg" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_Video8_Tapping_1.jpg" width="427" height="">
<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_Video8_Tapping_2.jpg" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_VHS_Tapping_4.jpg" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Sony-SLV-T2000_VHS_Tapping_6.jpg" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/" width="400" height="">


<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Pinning_of_VHS_pin_header_CN901_for_RF_Audio.png" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Pinning_of_Video8_Hi8_pin_header_CN102_for_RF_Video_Audio.png" width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-SLV-T2000-Video8-VHS/Pinning_of_VHS_pin_header_CN2_for_RF_Video.png" width="400" height="">


## LG V271


Test Point on the top right hand side of the mech, pads style test point.

<img src="assets/images/vhs/LG-V271/20241005_155707.jpg" width="400" height="">

<img src="assets/images/vhs/LG-V271/20241005_160609.jpg" width="400" height="">

<img src="assets/images/vhs/LG-V271/20241005_160602.jpg" width="400" height="">


## Panasonic HS-NV930


TW4501 - FM Mix Out (HiFi RF)

PB-FM ENV - (Video RF)

Left-hand side back of the mech, flat bar style test points.


<img src="assets/images/vhs/Pansonic-HS-NV930/20241006_204248.jpg" width="400" height="">

<img src="assets/images/vhs/Pansonic-HS-NV930/20241006_204300.jpg" width="400" height="">

<img src="assets/images/vhs/Pansonic-HS-NV930/20241006_105403_highlighted.jpg" width="400" height="">


## Panasonic DMR-EX95


Linear Tap added with add in PCB 

<img src="assets/images/vhs/Panasonic-DMR-EX95/Panasonic-DMR-EX95-External-1.jpg" width="400" height="">

<img src="assets/images/vhs/Panasonic-DMR-EX95/Panasonic-DMR-EX95-Internal-1.jpg" width="400" height=""><img src="assets/images/vhs/Panasonic-DMR-EX95/Panasonic-DMR-EX95-Internal-2.jpg" width="400" height="">

<img src="assets/images/vhs/Panasonic-DMR-EX95/Linear-Audio-Board.PNG" width="500" height="">


## Panasonic AG-2570


<img src="assets/images/vhs/Panasonic-AG-2570/Panasonic-AG2570-Front.png" width="600" height="">


TW2 ENVE Out - Video RF 

TW1 FM Mix -  HiFi RF

<img src="assets/images/vhs/Panasonic-AG-2570/Panasonic-AG2570-Test-Points.png" width="600" height="">

<img src="assets/images/vhs/Panasonic-AG-2570/Panasonic-AG-2570_Overview_IMG_9873.jpg" width="600" height="">


This is the same as most consumer decks of the era, but you have an IEC C13 with a proper grounding lug, ideal for running your BNCs ground to.


## JVC SR-MV45


<img src="assets/images/vhs/JVC-SR-MV45/JVC-SR-MV45-Overview.jpg" width="400" height="" >

- PB FM - TP105 - Video FM RF
- A.PB FM - TP2253

<img src="assets/images/vhs/JVC-SR-MV45/jvc-sr-mv45-tap-point.png" width="400" height="" >

<img src="assets/images/vhs/JVC-SR-MV45/jvc-sr-mv45-tap-point-close.png" width="400" height="" >


## Panasonic AG-7500



<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500-Front_IMG_0561.jpeg" width="600" height="" >


<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500-Front_overview_IMG_0562.jpeg" width="400" height="" >

Both taps on the Head Amp board (first board behind the drum)


<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500_IMG_0461_2.jpeg" width="400" height="" >

Video RF: Pin 15 Video Amp IC3 (Directly adjacent to the metal tin)

<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500_IMG_0454.jpeg" width="400" height="" >

Hi-Fi RF: Pin 6 Hi-Fi Amp IC2 (Underneath the metal tin)

<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500_IMG_0458.jpeg" width="400" height="" >

I had started working out amp values, and this was as far as I got (so they may be incorrect)
Input impedance: 10k for both Video and Hi-Fi
Video: 62-ohm, 9.2 gain (measured roughly 200mV p-p)
HiFi: No amp necessary? I was measuring around 2V p-p but that could be way wrong.

Unfortunately I got as far as soldering my cables, and as soon as I got my holes drilled and the BNC jacks installed the capstan shit the bed and I couldn't measure/double check anything further. I was able to get a couple of test captures (of like 10-sec) each with a DdD to confirm I had the right spots before going through all the mounting..

Was planning to mount the amp internally (which I have on order atm, you know when those will ship out?). When I get back home I can take a quick pic for the power tap locations. 

The board with all of the fuses towards the back is the power supply, and all the test points on the left side are all of the rails. So easy 5, 12, 24 + gnd places to pull from. I figure the small open cavity off to the left of that (with the two circle cutouts) is probably a good mounting position for one.

<img src="assets/images/vhs/Panasonic-AG-7500/Panasonic-AG-7500-Back-02.jpeg" width="600" height="" >


[Discord Ref Link](https://discord.com/channels/665557267189334046/782578245408653313/1353941458536894579)


## Philco Itautec PVC-HF20


From the brazilian Philco division. HiFi, Video and head switch taps available in 3 bars, one each, located in the same place, near the tuner. It's easy to find them, but a little hard to solder.

The upper one (next to RCAs) is HiFi tap (marked as HIFI_ENV.)
The middle one is head switch tap (marked as H.SW.)
The downside one is Video FM tap (marked as ENV.)

https://discord.com/channels/665557267189334046/687532251868823553/1355669557901263060


## Thomson-VPH5950-R7000


<img src="assets/images/vhs/Thomson-VPH5950-R7000/Thomson-VPH5950-R7000_Tap_0.jpg" width="400" height="">

<img src="assets/images/vhs/Thomson-VPH5950-R7000/Thomson-VPH5950-R7000_Tap_1.jpg" width="400" height="">

[Manual](https://archive.org/details/manual_VPH6950_SM_THOMSON_EN_DE_ES_FR_IT)


## Hitachi_VT-FX621A_VT-FX623A_VT-FX621AW_VT-MX223AW_VT-MX425AW


<img src="assets/images/vhs/Hitachi_VT-FX621A_VT-FX623A_VT-FX621AW_VT-MX223AW_VT-MX425AW/Hitachi VT-FX621A VT-FX623A VT-FX621AW VT-MX223AW VT-MX425AW_20250217_162736.jpg" width="400" height="">

<img src="assets/images/vhs/Hitachi_VT-FX621A_VT-FX623A_VT-FX621AW_VT-MX223AW_VT-MX425AW/Hitachi VT-FX621A VT-FX623A VT-FX621AW VT-MX223AW VT-MX425AW_20250227_163634.jpg" width="400" height="">

Hitachi VT-FX621A VT-FX623A VT-FX621AW VT-MX223AW VT-MX425AW 
Pin 1: PB FM 10uf
Pin 6: GND 

[DD86 Discord Note](https://discord.com/channels/665557267189334046/782578245408653313/1344840863989239828)


## Panasonic-NV-HD6060



<img src="assets/images/vhs/Panasonic-NV-HD6060/Panasonic-NV-HD6060-Front.png" width="400" height="">

<img src="assets/images/vhs/Panasonic-NV-HD6060/Panasonic-NV-HD6060-Service-Manual-Head-Amplifyer.png" width="400" height="">

<img src="assets/images/vhs/Panasonic-NV-HD6060/Panasonic-NV-HD6060_Head_Amp_ICs.jpeg" width="400" height="">





# BetaMax Decks


Sony generally used the generic 2.54mm "DuPont" header pins on their VCR units across formats for test points, so you can easily use DuPont Connectors [Cable Guide & Links](Hardware-Installation-Guide) to tap into these decks.


## Sanyo VTC5000


<img src="assets/images/Beta/Sanyo-VTC5000/Sanyo-VTC5000-Front-Sony-ILCE-6000-2023.03.19-13.25.04.jpg"  width="400" height="">

ADA4857 Amp Config:

Single Channel + Mono

Impedence: 
60kOhm

Gain: 
560Ohm / 120Ohm 

Power: 11-12v Regulated is labled the back of power supply PCB.

DuPont & Bulkhead 

Alignment Test Point (3x 2.54mm header pins) 3rd one right back orientation 3rd one left front orientation.

Ground can be used via the head amplifyer sheilding. 

Full-size bulkhead, 1/2 inch drill for the plastic with guide hole melted via soldering iron tip, do pay attention to the audio potentiometer pots when drilling and placing your bulkhead as they are delicate but easily replaceable.

<img src="assets/images/Beta/Sanyo-VTC5000/Sanyo-VTC5000-Top-Mech-Sony-ILCE-6000-2023.03.19-13.30.51.jpg"  width="800" height="">


<img src="assets/images/Beta/Sanyo-VTC5000/Sanyo-VTC5000-RF-Tap-Sony-NEX-3N-2022.09.01-20.49.52.JPG"  width="400" height="">


## Sony SL-C40 ES


<img src="assets/images/Beta/Sony-SL-C40-ES-Betamax/Sony-SL-C40-ES-Betamax-External-Example.jpg" width="400" height=""><img src="assets/images/Beta/Sony-SL-C40-ES-Betamax/Sony-SL-C40-ES-Betamax-Test-Points-IMG_20221204_000609.jpg" width="366" height="">

Test points on the left side of the main board, there is a 3 pin header and a 5 pin header.


1.  Pin 5 - Video RF

2.  Pin 2 - Ground


## Sony SL-F1 E/UB


E is Europe model, UB is UK I think?
CN3 on the underside of the video sub-board

Note, The numbering in the schematic/block diagrams seems to be the inverse of the numbering on the pcb diagram and on the actual silk-screening on the pcb. Pin4 is clearly ground, not pin 2. 

01. PB CTL
02. RF SW(2)
03. PB Y-RF (video RF)
04. GND
05. RF SW(1)

<img src="assets/images/Beta/Sony-SL-F1_E-UB/Sony-SL-F1-Probe-Overhead-Cropped.jpg"  width="400" height="">

The SL-2000 is the US version of this, may or may not have the same connector.
See also notes on betamax palsite about unit for servicing notes (important to replace caps in TT-F1 tuner/timer/power supply module if not done already and that is used.)

http://www.palsite.com/slf1tech.html


## Sony SL-2710


RF info:

Video RF tap points are located near the head drum:


- Pin 3 signal
- Pin 4 ground


If signal is low, turning knobs to the right of tap points and returning to their original positions may improve output.

Capture/processing issues:

Captures from recordings that have HiFi audio result in bright video output with vhs-decode.

Captures from recordings with linear audio result in normal expected video levels, although luminance shifts appear to cause tbc disruptions. 

Various captures attached for reference with variable info in file names


<img src="assets/images/Beta/Sony_SL-2710/Sony_SL-2710_Front.jpg"  width="400" height=""><img src="assets/images/Beta/Sony_SL-2710/Sony_SL-2710_Back.jpg"  width="400" height=""><img src="assets/images/Beta/Sony_SL-2710/Sony_SL-2710_Internal_Overview.jpg"  width="400" height="">

<img src="assets/images/Beta/Sony_SL-2710/Sony_SL-2710_RF_Video_Tap_Point_Overhead.jpg"  width="400" height=""><img src="assets/images/Beta/Sony_SL-2710/Sony_SL-2710_RF_Video_Tap_Point.JPG"  width="400" height="">



## Sony SL-HF85D-SL-HF860


<img src="assets/images/Beta/Sony-SL-HF85D-SL-HF860/IMG_5149.jpeg"  width="400" height="">

<img src="assets/images/Beta/Sony-SL-HF85D-SL-HF860/IMG_5152.jpeg"  width="400" height="">

<img src="assets/images/Beta/Sony-SL-HF85D-SL-HF860/IMG_5157.jpeg"  width="400" height="">

<img src="assets/images/Beta/Sony-SL-HF85D-SL-HF860/IMG_5159.jpeg"  width="400" height="">


## Pioneer-DVR-RT602H


<img src="assets/images/VHS/Pioneer/Pioneer-DVR-RT602H/Pioneer-DVR-RT602H_video_RF_out.png" width="400" height="">

<img src="assets/images/VHS/Pioneer/Pioneer-DVR-RT602H/Pioneer-DVR-RT602H_video_RF_tap.png" width="400" height="">

<img src="assets/images/VHS/Pioneer/Pioneer-DVR-RT602H/Pioneer-DVR-RT602H_video_RF_tap_soldered.JPG" width="400" height="">



## Toshiba-V608F-V728F


BW005 - 1 PB-YC

BN002 - 5 PB HiFi FM 

<img src="assets/images/VHS/Toshiba-V608F-V728F/PXL_20251229_191452642.RAW-01.COVER.jpg" width="400" height="">

<img src="assets/images/VHS/Toshiba-V608F-V728F/PXL_20251229_191505016.RAW-01.COVER.jpg" width="400" height="">

<img src="assets/images/VHS/Toshiba-V608F-V728F/PXL_20251229_191458127.RAW-01.COVER.jpg" width="400" height="">

<img src="assets/images/VHS/Toshiba-V608F-V728F/Toshiba-V608F-V728F_Schematic.png" width="400" height="">




# VHS & 8mm Combi Decks






## Sony-WV-TV1-Hi8-VHS


VHS Video RF

Hi8 tap point found under this sheided box (not needed for operation)

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-WV-TV1-Hi8-VHS/20241019_160119.jpg"  width="400" height="">

However you will need to move up left to right (the back io facing towards you) due to a metal tab on the right side of the vcr.

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-WV-TV1-Hi8-VHS/20241109_234910.jpg"  width="400" height="">

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-WV-TV1-Hi8-VHS/20241109_234924.jpg"  width="400" height="">

left: vhs tap point, pins going right to left (4,3,2,1) (use pb rf)

right: hi8 tap point (use pb rf, pin 3)

Both work with standard 2.54mm DuPont connectors.

<img src="assets/images/RF-Tapped-Decks/Combo-Decks/Sony-WV-TV1-Hi8-VHS/20241019_152427.jpg"  width="400" height="">















# Sony 8mm


# <span style="color:red">**WARNING!!**</span>

[Dedicated Sony 8mm Wiki Page](Sony-8mm-Formats)

8mm camcorders can be finnicky and not all units deal with having a load connected to the RF test point very well, so do not expect smooth sailing here [without reading the hardware guide](https://github.com/oyvindln/vhs-decode/wiki/Hardware-Installation-Guide) as a decoupling cap (10uf) can be required but it is recommended to use an [ADA4857 amplifier](Amplifier-Setup-Guide).

If you have no experience with soldering/electronics attempting to do RF capture of 8mm may therefore prove challenging. VCRs tend to be easier to work with but those tend to be very expensive and also usually require a fair bit of service as many of the models often have issues with both electronics and mechanical faults. 

Sony's newer 8mm camcorders can already give excellent results with lossless conventional capture (Via S-Video) if cleaned and in good head condition so the gains from FM RF capture may not be as large as with other formats as there is no VBI data from camcorder media, however for deck recorded Video8/Hi8 this might not apply but RCTC data can only be easily extracted via FireWire.



# Digital8



## Sony Digital8 DCR-TRV840 (Video8 & Hi8) (NTSC)


Also Applys to,  DCR-TRV738E, DCR-TRV740, and DCR-TRV740E.

NOTE: May require 10uf cap, DCR-TRV740 does.

[User Manual](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Sony-8mm/Sony-Digital8-DCR-TRV840/Sony_Digital8_DCR-TRV240_DCR-TRV340_DCR-TRV740_DCR-TRV840_User_Manual.pdf) / [Service Manual](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Sony-8mm/Sony-Digital8-DCR-TRV840/Sony-Digital8-DCR-TRV840_DCR-738E_Service_Manual.pdf)

[Jig Method](https://github.com/oyvindln/vhs-decode/wiki/Hardware-Installation-Guide#jig-method) 20pin Jig Used

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV840/Sony-DCR-TRV840-Jig-Attached-PXL_20230217_183942830.MP.jpg"  width="400" height="">

At the back of the camcorder, battery area, there is a rubber or plastic grommet once removed exposes the Jig connection point for testing.

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV840/Sony-DCR-TRV840-Jig-PXL_20230208_015038775.jpg"  width="400" height="">

1. Pin 5 - PB RF (Video/Audio)

2. Pin 6 - Ground

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV840/Sony-Digital8-DCR-TRV840-Jig-Points.PNG"  width="400" height="">


## Sony Digital 8 DCR-TRV238E (Video8 & Hi8) (PAL)


<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV238E/Sony-Digital8-TVR238E_With_Notes.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV238E/Sony-Digital8-DCR-TRV238E-Jig-Pinout.png"  width="400" height="">


1. Pin 6 - PB RF (Video/Audio)

2. Pin 5 - Ground


## Sony Digital8 DCR-TRV355E


16-pin JIG

Pin 3 - Signal 

Pin 4 - Ground

Requires Capacitor In Line

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV355E/Sony-Digital8-DCR-TRV355E-Side.png"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV355E/Sony-Digital8-DCR-TRV355E-RF-Tap.jpeg"  width="400" height="">


## Sony Digital8 DCR-TRV320E


20 Pin Jig

Pin 5 - Signal 

Pin 6 - Ground 

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV320E/DCR-TRV320E_2023.08.04_Back.png"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV320E/DCR-TRV320E_2023.08.04_005176.png"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV320E/DCR-TRV320E_Jig_Point_20pin.png"  width="400" height="">


## Sony Digital8 DCR-TRV480


16-pin JIG 

OEM JIG `CPC jig connector (J-6082-539-A)`

Pin 2 - Signal 

Pin 6 - Ground


<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV480/Sony-Digital8-DCR-TRV480-Jig-Info.PNG"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV480/Sony-Digital8-DCR-TRV480-Back-Top.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV480/Sony-Digital8-DCR-TRV480-Front-Top.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV480/Sony-Digital8-DCR-TRV480_Jig.jpg"  width="400" height="">


## Sony Digital8 DCR-TRV460


Apply's to DCR-TRV360/TRV361/TRV460/TRV460E/TRV461E.

16-pin JIG 

Pin 2 - Signal

Pin 6 - Ground

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV460/Sony-Digital8-DCR-TRV460-16-pin-jig-10uf-cap.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV460/Sony-Digital8-DCR-TRV460-Test-Points.png" width="400" height="">


## Sony Digital8 DCR-TRV210E


Pin 6 (REG GND)

Pin 5 (RF PB) 

Connector CN910 on board VC-213. No internal capacitor. 

20 pin Jig Board, 47 uF external capacity added to jig board.

Sony DCR-TRV210E = 1 kOhm Output Impedence

DCR-TRV103/TRV110/TRV110E/TRV110P/TRV203/TRV210/TRV210E/TRV310/TRV310E/TRV310P/TRV315/DCR-TR7000/TR7000E/TR7100E 

All share the same service manual. So this information might be true for all of those


<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV210E/DCR-TRV210E_Schematic.png" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV210E/DCR-TRV210E_Schematic_2.png" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Digital8-DCR-TRV210E/DCR-TRV210E_Tapping.jpeg" width="400" height="">













# Video 8 


## Sony Video8 EV-A60 (NTSC)


Right-hand side of the mech, connector CN402

Standard 2.54mm header pins used. 

Pin 1 - Ground

Pin 3 - PB RF

Pin 4 - PCM PB (Hi8 Models Only)


<img src="assets/images/Sony-8mm/Sony-Video8-EV-A60/Titan91-DSC_3183.JPG"  width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Video8-EV-A60/Titan91-DSC_3186.JPG"  width="400" height="">


## Sony Video8 PAL-VPL150


<img src="assets/images/Sony-8mm/Samsung-Video8-PAL-VPL150/Samsung-PAL-VPL150_2023.09.09_18.41.46.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Samsung-Video8-PAL-VPL150/Samsung-PAL-VPL150_2023.09.09_18.42.14.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Samsung-Video8-PAL-VPL150/Samsung-PAL-VPL150_2023.09.09_18.42.19.jpg"  width="400" height="">

<img src="assets/images/Sony-8mm/Samsung-Video8-PAL-VPL150/Samsung-PAL-VPL150_2023.09.09_18.49.34.jpg"  width="400" height="">

jig connector: 3710-000413

https://es.farnell.com/en-ES/samtec/fte-107-03-g-dv/header-0-8mm-2x7way-smt/dp/3668177

`CONNECTOR-SOCKET;14P,2R,0.8mm,STRAIGHT,S`


## Sony Video8 CCD-TR517


`XR` Era Camcorder

Pin 5 - Signal 

Pin 6 - Ground

<img src="assets/images/Sony-8mm/Sony-Video8-CCD-TR517/Sony-Video8-CCD-TR517-Side.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Video8-CCD-TR517/Sony-Video8-CCD-TR517-Jig-1.png" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Video8-CCD-TR517/Sony-Video8-CCD-TR517-Jig-2.png" width="400" height="">






# Hi8


## Sony Hi8 CCD TVR66E


FPC adapter is six pin and secured to to the battery by Gorilla double sided tape to strain relief the fpc

10uF NP cap on pcb, but I have not experimented with other values much. 4dB gain on DdD appears optimal.

(numbered 1-16 from top)

Pin 6 is Signal

Pin 8 is Ground 

<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV66E/Sony-Hi8-CCD-TRV66E_2023.08.06_12.09.56.jpg" width="600" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV66E/Sony-Hi8-CCD-TRV66E_2023.08.06_08.31.17.jpg" width="300" height="">
<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV66E/Sony-Hi8-CCD-TRV66E_2023.08.06_08.31.43.jpg" width="300" height="">


## Sony Hi8 TVR318


[Jig Method](https://github.com/oyvindln/vhs-decode/wiki/Hardware-Installation-Guide#jig-method) 16pin Jig + Cap Used (Appears to require external amplification on inital testing)

<img src="assets/images/Sony-8mm/Sony-Hi8-TRV318/Sony-Hi8-TRV318_2023.03.17_15.36.24.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-TRV318/Sony-Hi8-TRV318_2023.03.17_15.37.07.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-TRV318/Sony-Hi8-TRV318-Jig-Cover_2023.03.17_15.41.09.jpg" width="275" height="">
<img src="assets/images/Sony-8mm/Sony-Hi8-TRV318/Sony-Hi8-TRV318-Cover-Removed_2023.03.17_15.38.51.jpg" width="300" height="">


## Sony Hi8 CCD TRV615


[User Manual](https://github.com/oyvindln/vhs-decode/assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Hi8-CCD-TRV615-User-Manual.pdf) / [Service Manual](https://github.com/oyvindln/vhs-decode/assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Video8-Hi8_CCD-TRV15_TRV15E_TRV15EP_TRV15PK_TRV25_TRV25PK_TRV35_TRV35E_TRV65_TRV65PK_TRV85_TRV93_TRV215_TRV61.pdf)

`XR` Era Camcorder 

16 Pin Jig

Pin 6 - Signal 

Pin 8 - Ground

<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Hi8-CCD-TRV615_Jig_Point_16pin.png" width="306" height=""><img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Hi8-CCD-TRV615-Jig-Point.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Hi8-CCD-TRV615-Top.jpg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-CCD-TRV615/Sony-Hi8-CCD-TRV615-Jig.jpg" width="400" height="">


## Sony Hi8 EV-S1000E


Pin 1 (GND)

Pin 7 (PB RF) 

Sony EV-S1000E = 1 kOhm - Output Impedence

Connector CN005 on board RP-74 behind the mechm, no internal capacitor.

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S1000E/EV-S1000_Schematic.png" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S1000E/EV-S1000_Tapping_1.jpeg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S1000E/EV-S1000_Tapping_2.jpeg" width="400" height="">


## Sony Hi8 EV-S9000


Pin 1 (GND)

Pin 3 (PB Y) 

Sony EV-S9000E = 1.3 kOhm - Output Impedence

Connector CN001 on board RP-165, no internal capacitor.

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S9000/EV-S9000_Schematic.png" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S9000/EV-S9000_Tapping_1.jpeg" width="400" height="">

<img src="assets/images/Sony-8mm/Sony-Hi8-EV-S9000/EV-S9000_Tapping_2.jpeg" width="400" height="">







# Philips VCR


## N1500


## N1700


## N1481


<img src="assets/images/RF-Tapped-Decks/Philips-VCR/Phlips-VCR-N1481/PXL_20230524_133227492.jpg" width="400" height="">
<img src="assets/images/RF-Tapped-Decks/Philips-VCR/Phlips-VCR-N1481/PXL_20230524_133257236.jpg" width="400" height="">
<img src="assets/images/RF-Tapped-Decks/Philips-VCR/Phlips-VCR-N1481/PXL_20230524_135406628.jpg" width="400" height="">
<img src="assets/images/RF-Tapped-Decks/Philips-VCR/Phlips-VCR-N1481/PXL_20230524_141215687.jpg" width="400" height="">

## VR2020





# Broadcast Tape Formats


These are video-tape formats that were used in broadcasting and prosumer production this ranges from 2" Quad to Umatic the only pro level colour-under format, ware as formats like SMPTE-C are closer to LaserDisc. 

Formats like BetaCam have chroma/luma separated tracks for notable example. 














# Umatic Decks



There is two types of Umatic decks standard Umatic with Lo-Band PAL/NTSC and Hi-Band PAL and then the later to last generation decks with Umatic SP with HiBand PAL/NTSC.


## Sony BVU-800


Should apply to  NTSC / PAL / SECAM versions.

Tap point is TP29 on board YD.


<img src="assets/images/Umatic/Sony-BVU-800/Sony_BVU_800_Font.jpg" width="400" height="">
<img src="assets/images/Umatic/Sony-BVU-800/BVU-800P.jpeg" width="400" height="">

<img src="assets/images/Umatic/Sony-BVU-800/BVU-800_1.jpg" width="400" height="">


## Sony VO-5630


Tri-standard Umatic Deck (NTSC / PAL / SECAM).

Video RF tap point is TP18 on board RP-8B.

<img src="assets/images/Umatic/Sony-VO-5630/VO-5630_Front.jpg" width="500" height="">

<img src="assets/images/Umatic/Sony-VO-5630/VO-5630_Top_Board.jpg" width="400" height=""><img src="assets/images/Umatic/Sony-VO-5630/VO-5630_Test-Point.jpg" width="400" height="">


# SMPTE 1" Type C Decks


Wildly found in UK/USA/France 


## Sony BVH-3100PS


Sony BVH-3100 (Applies to NTSC/PAL/SECAM versions)

Behind the control panel the first card on the top, number 7 VO-16

First test point is on the left hand side TP12 is video FM no capacitor required on initial testing. 

Behind the control panel, you can access a RF test point on the top board (VO-16). It's the first thing on the left, called TP12.

RF Captures have been made without caps, more testing required.

<img src="assets/images/SMPTE-Type-C/Sony-BVH-3100PS/BVH-3100PS_1.jpg"  width="400" height="">

Test Point Location:

<img src="assets/images/SMPTE-Type-C/Sony-BVH-3100PS/BVH-3100PS_2.jpg"  width="400" height="">



# SMPTE 1" Type B Decks


Widely found in Germany/Mainland Europe 

Decks Yet to be tapped and tested 


# Open Reel Formats


These are formats that are non-cassette based like film reels and are manually laced onto a take-up reel for playback or recording, and pre-dates most formats you will see or know about in most common use.


# EIAJ


EIAJ is the open-reel predicator format to consumer videotape using standard 1/2 magnetic tape.

1960's to 1970s prosumer/commercial recording on the lower end and consumer end.


## Sony AV-3670CE


Take the VTR out of its wooden box, Board V3 is located at the front of the machine.

Test point TP207 is located in the middle of the board. It's called TP207 in the manual, though on the board it may just be called "TP7".
The point is located directly to the right of the text.

Use a capacitor, especially if you want to monitor the composite output at the same time otherwise, the RF level will collapse.

<img src="assets/images/EIAJ/Sony-AV-3670CE/Sony-AV-3670CE-Top-Of-Unit.png" width="400" height=""><img src="assets/images/EIAJ/Sony-AV-3670CE/Sony-AV-3670CE-Back-Of-Unit.png" width="400" height=""><img src="assets/images/EIAJ/Sony-AV-3670CE/Sony-AV-3670CE_Electronics.jpg" width="400" height=""><img src="assets/images/EIAJ/Sony-AV-3670CE/Sony-AV-3670CE-Video-RF-Point.jpg" width="400" height="">




# BetaCam & Betacam SP


Decks Yet to be tapped and tested 



# Optical Formats


# LaserDisc


## LD-1100

TO DO 
