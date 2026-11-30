# Amplification R&D 


This document has notes on amplifier development and a list of off-shelf amps in testing and available to buy and other misc notes.

This doc is mostly related to the improvement of the CX Cards SNR or signal-to-noise ratio. 


# Standardised Boards 


## ADA4857


> [!TIP]
> Do not use PCBway for less then 5 unit orders, you will pay 3 times more then KoFi for a single built amplifier. 

Order Links: [ADA4857 KoFi](https://ko-fi.com/s/757bc4adbd) / [ADA4857 PCBway](https://www.pcbway.com/project/shareproject/ADA4857_Amplifyer_08b179d9.html)

<img src="assets/images/Hardware/ADA4857-Amplifier-Breakdown-v1.png" width="400" height="">

Developed by Rene Wolf as a second generation, "adjust per unit" impedence matched amplifier board based around using two ADA4857 aplifyer ICs with 0805 pads for gain/input termination so requires an assortment resistor book and a entry to mid range benchtop type digital store oscilloscope.

Full name `vhs-rf-amp-ada4857` [ADA4857 GitLab Repo](https://gitlab.com/wolfre/vhs-rf-amp-ada4857).


## Analogue Devices AD8367 


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/Analog-Devices-ADV8367-RMS-Sony-ILCE-6000-2023.03.08-21.19.49.JPG" width="400" height="">

The AD8367 is no longer recommended as the input termination is internal to the IC at 200Ohm, and using 0603 parts making it harder to modify to suit and match impedance for a VCR and the default 200ohm is often not optimal on all decks, the ADA4857 is recommended instead, but this can work for some decks not all.

The AD8367 boards are 3-5v range only if voltage is 6-12v+ a buck boost converter or regulator to lower the voltage will be required. Jumper configuration in automatic gain mode "AGC" is both pairs with jumpers as shown in image.

The most commonly deployed off-shelf RMS amplifier considered the go-to for HiFi/Video FM from tape and laserdisc formats, using 0603 parts it can be user modified if required.


[AliExpress](https://www.aliexpress.com/item/32860308324.html)


## vhs-rf-amp-sgm8302


[GitLab Repo](https://gitlab.com/wolfre/vhs-rf-amp-sgm8302)


Rene Wolf's first generation amplifier for due duel channel capture using the sgm8302 amplifier IC.


<img src="https://gitlab.com/wolfre/vhs-rf-amp-sgm8302/-/raw/main/render-1.0.png" width="400" height="">



## Analog Devices Dual Channel OPA AD605


An off shelf board that is widely available on AliExpress.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/Analog-Devices-AD605-Sony-ILCE-6000-2023.03.09-01.46.49.JPG" width="400" height="">


## Texas Instruments OPA657 


(Confirmed on LD players)

<img src="https://raw.githubusercontent.com/tandersn/cxadc-hw-mod/main/X_Pictures/opa657/IMG_20221201_134947_816.jpg" width="400" height="">


## Texas Instruments OPA690 


Used by the DomesDayDuplicator


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/DdD-OPA690-Sony-ILCE-6000-2023.03.09-01.56.59.jpg"  width="300" height="">



# Notes



# Note: Testing list



## AD605

https://www.aliexpress.com/item/AD605-VGA-Dual-Channel-Voltage-module-Control-Adjustable-Gain-Amplifier-Module-Low-Noise-High-Precision-5V/33026097817.html
23GBP with VAT

The way the board is supplied, the 2 channels aren't configured the same.

Absolute gain range programmable
−14 dB to +34 dB (FBK shorted to OUT) through
0 dB to 48 dB (FBK open)

One channel has FBK shorted to OUT (-14 to +34) gain range, and the other channel has FBK open (0 to 48db) range, controlled by R5 and R6.


## OPA690

Used by the DomesDayDuplicator

https://www.aliexpress.com/item/33008732817.html


## OPA657 - In testing


https://www.aliexpress.com/item/32790115607.html


## LT1252

Analog Devices Linear Technology LT1252 Low-Cost Video Amplifier (built for application used by CubeTec's BetaCam add-in boards for example)