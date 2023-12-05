# Amplification R&D 

This document has notes on amplifier development and a list of off-shelf amps in testing and available to buy and other misc notes.

This doc is mostly related to the improvement of the CX Cards SNR or signal-to-noise ratio. 


# Standerdised Boards 


## vhs-rf-amp-sgm8302


By Rene Wolf [Link](https://gitlab.com/wolfre/vhs-rf-amp-sgm8302)

<img src="https://gitlab.com/wolfre/vhs-rf-amp-sgm8302/-/raw/main/render-1.0.png" width="600" height="400">


## Analogue Devices AD8367 

an RMS amplifier considered the go-to for HiFi/Video FM from tape and laserdisc formats.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/Analog-Devices-ADV8367-RMS-Sony-ILCE-6000-2023.03.08-21.19.49.JPG"  width="600" height="400">


## Analog Devices Dual Channel OPA AD605 (In-testing)


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/Analog-Devices-AD605-Sony-ILCE-6000-2023.03.09-01.46.49.JPG"  width="600" height="400">


## Texas Instruments OPA657 


(Confirmed on LD players)

<img src="https://raw.githubusercontent.com/tandersn/cxadc-hw-mod/main/X_Pictures/opa657/IMG_20221201_134947_816.jpg"  width="600" height="400">


## Texas Instruments OPA690 (Used by the DomesDayDuplicator)


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/DdD-OPA690-Sony-ILCE-6000-2023.03.09-01.56.59.jpg"  width="450" height="">



# Notes

## 4 Chip CX card
https://hellocctv.en.ec21.com/Conexant_23881_ChipSet_DVR_Cards--3404368_3476920.html

## Solder Paste & Flux (Genuine Antech)
https://amtechdirect.com/shop/amtech-nws-4200-tf-water-washable-anti-oxidation-tacky-solder-flux-orm1-30cc-syringe/

# Note: Testing list

## AD8367 - Standerdised

https://www.aliexpress.com/item/32860308324.html - 12GBP (14GBP with VAT)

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

Analog Devices Linear Technology LT1252 Low-Cost Video Amplifier (built for application used by CubeTec for example)
