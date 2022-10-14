# The Complete List of Confirmed Known VCR RF Points

RF Tap is what we call an added RF output to an VCR i.e its been tapped for RF.

This list is a work in progress based on service manuals and direct user experiences, and try's to include images for clear examples of working setups.

To install an fixed RF tap point (Mounted BNC/SMA) first find your video RF and or HiFi test points:

Video RF:

**RF Y, RF C, RF Y+C, V RF, PB, PB.FM, V ENV, ENV, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE**

HiFi Audio:

**HIFI, A.PB, A-Out, A ENV, HIFI Envelope**

**Note!:** Most decks will also have an composite test point this can be useful for adding an composite output on SCART only decks.

**Note!:** If your VCR was serviced likely there is some pen marks on the board at these locations

# Required items for making an permanent RF Tap

You will need the following items:

* Philip's & Flathead Standard Screwdrivers & ESD/Ceramic Tweezers.

[BNC Algator](https://www.aliexpress.com/item/4000026701711.html?) / [BNC Hook](https://www.aliexpress.com/item/33061527421.html?) / [BNC Standard](https://www.aliexpress.com/item/1005003950007418.html?) Probes Can be used solderless hook-up, but may not have as reliable signal or be as user convenient.

* A Soldering Iron We recommend the [PIENCL](https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron/) or [RHAEGON](https://www.rhaegontools.com/products/soldering-iron)
* Metal Soldering Iron Tip Cleaner (A clean & tinned tip is a happy long lasting tip)
* Lead-Free or 60/40 Leaded Solder
* [Flux](https://www.google.co.uk/search?q=MG+Chemicals+8341) & Generic Solder Wicking
* Heat shrink (Assortment box / Electrical Tape & or Hot-Glue)
* A 50 ohm BNC connector normally a bulkhead, or [thread mounted](https://www.aliexpress.com/item/4000639816847.html?).
* 50-100cm of RG316 or RG178 50 ohm coaxial cable
* Generic Flush Side Cutters
* 10-100uf Capacitor standard or audio grade (Generic assortment boxes are cheep)

**Plastic back units** can be marked and then poke/rimmed melted via soldering iron at 340°C be careful not to over do it, and cut the excess off with cutters for a flush mounting of your connector.

**Metal Units** may require an 1/2inch drill bit ideal for Bulkheads this is useful on decks like the MD/AG SVHS lines with blank or user-replaceable add-in module panels for external deck control.

# (S)VHS PAL

## Panasonic NV-HS950B:

Should apply to most K-Deck variant VCR'S, AG1980, NV-HS1000 etc

**NOTE!** The head amplification board may have cracked solder joints even if serviced the amplification module & shielding should be removed for inspection & properly reflowed with flux and 99% Isopropanol brushing clean the area if cracked like in images.

**NOTE!** this is a direct tap testing deck you do not need to directly tap the head amplifier but you can if you want.

4 Philips screws on the sides pull outwards and lift from the back sides, metal is stamped so be careful not to slice fingers via sliding them across the edge.

![NV-HS950B-Overview](assets/images/vhs/Pansonic-NV-HS950-Sony-ILCE-7RM3-2022.10.12-01.49.36.JPG)

![NV-HS950B-ENV-Full](assets/images/vhs/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.16.52.JPG)

![NV-HS950B-ENVE-Macro](assets/images/vhs/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.19.30.JPG)

![NV-HS950B-Back-Ports](assets/images/vhs/Pansonic-NV-HS950-Sony-ILCE-7RM3-2022.10.12-01.58.34.JPG)

Standard test point tap, can fit an 25v 10uf cap nicely inside the removable TBC module easy access to solder-able surface for grounding, then thread RG178 cable though the plastic mounting gap to a BNC.

### Direct Head Amp Tapping

![](assets/images/vhs/Pansonic-NV-HS950-Sony-ILCE-7RM3-2021.11.26-06.53.37_Inked.jpg)

01. Head Amplifier Board (Green Connector) Pin 10 Direct RF C (Tested Working VHS issues with SVHS) (Pin 11 does not work)

02. Head Amplifier Board (Green Connector) Pin 16 Direct Audio RF

Requires an 10uf capacitor in-line for SVHS RF captures on direct taps the signal is just too low otherwise.

03. Test Point TL3001 RF C (VIDEO ENVE) Requires 10uf cap. (VHS/SVHS Work)

04. Test Point TP2001 RF Head Switching (H.SW)

05. Test Point TW4S02 HIFI Audio Tap (Left Side)

## Panasonic AG5700

01. TP3301 ENV Test point on top of main pcb (which is RF C from head amp via 0.01 uf capacitor) - tested ok with DDD

02. todo: hi-fi

## SANYO VHR-VT221A / NZ (Made by Orion?)

01. TP4002 Video Envelope

02. TP4001 Head Switching Pulse


## Samsung made VCR Range late 90s and on (including early 2000s and later Sony)

![Samsung-SV623F](assets/images/vhs/samsung_SV623F_mech_out.JPG)

Test points on Samsun SV-6213 with mechanical mechanism removed

Test points are typically wires with a hole underneath on the left side of the mechanism.

With the Domesday duplicator at least, it seems the test point ground doesn't work very well. So far I got the best result by connecting to the vcr mechanism chassis rather than the test point ground and putting a 0.1 uf film capacitor between the env wire and wire for capturing. May still need some more adjustments to work optimally but not sure.

01. TP301 ENV - Video RF

02. TP302 A-Out Audio RF

03. TP303 V-Out Composite Video

04. TP602 HD SW - Head Switching Signal

05. TP601 CTL - Control Track Signals

06. W022 GND - Grounding

## Sony late 90s/early 2000s (SLV-SE60)

![SLV-SE60](assets/images/vhs/Sony_Vcr_Test_Point.jpg)

Test points on connector with shielding around it behind head drum (CN262)

01. PB RF - Video RF
02. RF SWP - Head switching signal
03. GND - Ground
04. CTL - Control track signal
05. AV ADJ - Pin used to activate head switch point adjustment

Separate 2-pin connector for FM audio right of mechanism (CN341 on SLV-SE60 and similar, C362 on SLV-SE800 and related, may be different on others)

01. GND
02. HF ADJ - Audio FM (Needs test)

## Notes

For the PAL variants at least, it seems these often have some capacitors in the power supply go bad, which can cause interference on image on normal playback, and failure to turn on depending on which ones are bad.

# Samsung SV-DVD (1E) line (DVD/VHS Combo Decks)

They have a dedicated header of test points called TP01

01. V. Out - Composite Video
02. A. Out - Baseband Audio Out (HiFi Point unknown)
03. V. ENV - Video RF
04. H' D SW - Head Switching Signals
05. CTL - Control Signals
06. GND - Ground Pin

## Bush VCR925NSIL (Orion-made)

Test Point's are Left hand side bar style next to TV pack.

![Bush-VCR925NSIL](assets/images/vhs/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.25.06.jpg)

01. HiFi - HiFi RF
02. H.SW - Head Switching Signals
03. V. ENV - Video RF (Needed an cap used 100uf)
04. Service (Unknown Need to Check Service Manual)

![Bush-VCR925NSIL](assets/images/vhs/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.24.38.jpg)

Deck With mechanical and Fused IEC14 & BNC Bulkhead Mods

![](assets/images/vhs/Bush-VCR925NSIL-Sony-ILCE-7RM3-2022.04.26-04.19.15.jpg)

## JVC HR-S9800U

01. A.FM
02. PB.FM

# Thomson vp-4650

pal/secam/ntsc Thomson vp-4650

01. PB_YC (PB On Board Label)

## Panasonic AG-MD280

![Overview Of Unit](assets/images/vhs/Panasonic-AG-MD830-Overview-Sony-ILCE-7RM3-2022.10.12-19.04.01.JPG)

01. Video PB TP6 (Test)

02. HiFi - Currently Unknown

Due to the removable back service panel easy bulkhead space for 2-6 BNC's.

# Panasonic AG-7150 (Professional 3U Rackmount Player)

![Overview Of Unit](assets/images/vhs/Panasonic-AG-7150-Overview-Sony-ILCE-7RM3-2022.10.12-19.02.32.JPG)

01. Video board 1, TP4 ENV - Video RF

02. HiFi - Currently Unknown

![RF Tapped Video Board](assets/images/vhs/Panasonic-AG-7150-Video-board-1-RF-Tapped-10uf-Sony-ILCE-7RM3-2022.10.12-22.06.06.JPG)

![RF Tapp Overview](assets/images/vhs/Panasonic-AG-7150-RF-Tapped-Cable-Routing-Sony-ILCE-7RM3-2022.10.13-00.59.02.JPG)

# Panasonic AG-5260 (Compact K-Mech)

All test points are accessible on the top board or underside of the board, 10uf cap on Video test point clean and stable both RF and conventional.

HiFi In Testing on this unit.

01. Video ENV TP1 (To the front side of the unit)

02. HiFi ENV TP5 (At the back side of the unit)

![Top Of Unit](assets/images/vhs/Panasonic-AG5620-Sony-NEX-3N-2022.09.16-07.30.12.JPG)

![Video ENV TP1](assets/images/vhs/Panasonic-AG5620-Sony-NEX-3N-2022.09.16-07.29.43.JPG)

![HiFi ENV TP5](assets/images/vhs/Panasonic-AG5620-Sony-NEX-3N-2022.09.16-07.30.05.JPG)

## Panasonic HD630B

Z-Mech, Easily accessible test points without mech removal needed, 10uf caps recommended and tested.

![Test Points Marked](assets/images/vhs/Panasonic-HD630B-Test-Points-Marked-Sony-ILCE-7RM3-2022.10.01-16.01.17.jpg)

Marked in order

01. TW26 CVBS Out - Composite Output (No caps required, full spec signal)

02. TW3 CVBS Input - Composite Input

03. TW501 FM Mix Out - HiFi RF

04. TW502 ENVE - Video RF

![RF-Taps](assets/images/vhs/Panasonic-HD630B-HiFi-ENVE-Tap-Sony-ILCE-7RM3-2022.10.01-18.58.54.JPG)

![Composite-Tap](assets/images/vhs/Panasonic-HD630B-CVBS-Out-Sony-ILCE-7RM3-2022.10.01-18.16.26.JPG)

![Back-Ports](assets/images/vhs/Panasonic-HD630B-Back-Ports-Sony-ILCE-7RM3-2022.10.03-01.00.27.JPG)

# BetaMax Decks

## Sanyo VTC5000

Alignment Test Point (3 Pin header) 3rd one right back orientation 3rd one left front orientation, had to sand the de-modulation boards shield as its prone to oxidation, 3ml of flux and lead-free solder for the grounding shield, and used a 100uf 16v electrolytic, and one trimmed and stripped 50cm BNC to SMA generic full-size bulkhead, 1/2 inch drill for the plastic with guide hole melted via soldering iron tip, do pay attention to the audio board potentiometer pots when drilling and placing your bulkhead as they are delicate but easily replaceable.

![Sanyo-VTC5000-RF-Tap-Sony-NEX-3N-2022 09 01-20 49 52](https://user-images.githubusercontent.com/56382624/188003164-03b00ffb-9f2b-4203-8f2f-ea76605f49fe.JPG)

# Video 8 & High8

# Umatic Decks

# BetaCam Decks
