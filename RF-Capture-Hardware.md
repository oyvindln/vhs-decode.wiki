# RF Capture Hardware


Next Page [RF Capture Guide](RF-Capture-Guide)

Previous Page [Hardware Installation Guide](Hardware-Installation-Guide)


# What are we looking for?


This is a sub-doc about ADC's & SDRs that can be used for the decode projects this list includes standardised and validated methods and workflows and new options. 

You can help expand this list via posting on the [Discord](https://discord.com/invite/pVVrrxd), [Sub-Reddit](https://www.reddit.com/r/vhsdecode/) or by emailing or messaging Harry (therealharrypm) (harry@opcomedia.com) directly.


# Format Divide


There are 3 Types of FM RF encoded analogue media.


### `Single Channel`


These are a single path/test point of tapping. Audio & Video alongside outher signals such as timecode is all in one modulated track but separate carriers, such as LaserDisc, Video8, Hi8 and BetaMax NTSC, making these easy to capture via a single ADC. 


### `Duel/Multi Channel`


Such as VHS, BetaMax PAL, and others ware the Video RF and HiFi RF are 2 separate RF paths or test points after the head amplifier and tracking stage.

This becomes a multi-channel situation when audio or linear/baseband audio output is required to be captured.


### `Duel Video Channel`


Such as W-VHS, BetaCam & BetaCam SP with 2 channels for Video RF and 1 channel for HiFi Audio + 2x Channel baseband for Linear Audio.

> [!NOTE]
> Older VHS & Betamax have Linear audio only, which requires a standard line-level audio ADC, Umatic, SMPTE-A/B/C and older formats only have Linear audio.


## The Technical bit 


The input frequency range required for most of the signals from HiFi to CVBS video is 1Mhz to 10Mhz at least, this can go upwards of 30Mhz for MUSE RF.

2msps = 1 Mhz of Bandwidth

So most archival class solutions today will be based around the 28-40msps minimum range sampling wise, of course this is wholly format dependent with HiFi RF requiring less than 10msps.

Other factors such as input LPF (low pass filters) makes common SDRs a very mixed viability for straight to file and onto decoding with ease.


# Standardised 


This is the list of devices that ware fully tested and are in active use.


## CX Card


The first and most affordable capture hardware in the decode projects for FM RF captures.

28.6msps 8-bit is the stock max speed, however we have long since modified these cards with drop-in crystal upgrades and then the clockgen mod.

40msps 8-bit / 54msps 8-bit (upto 57msps on some cards) - 

FM RF capture via the CX Card method has been further improved with external amplifiers.

[CX Cards Doc](CX-Cards)

<img src="assets/images/Hardware/CX-White-Front-Sony-ILCE-7RM3-2023.05.14-01.01.12.jpg" width="317" height=""><img src="assets/images/Hardware/CX-White-Sony-ILCE-7RM3-2023.02.02-10.48.18.PNG" width="400" height="">


## Amplifyers


| (Current) [ADA4857](https://gitlab.com/wolfre/vhs-rf-amp-ada4857) Dual Channel Amplifier   | (Old) [AD8367](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8367.pdf) AGC Amplifier               |
| ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| <img src="assets/images/Hardware/ADA4857-Amplifier-Breakdown-v1.png" width="400" height=""> | <img src="assets/images/Hardware/Analog-Devices-ADV8367-RMS-Sony-ILCE-6000-2023.03.08-21.19.49.JPG" width="400" height=""> |


## ADA4857


The dual channel ADA4857 IC based amplifier board is designed to work well with the high impedance output from the VCR head amplifiers, ideal for CX Card based Clockgen Mod setups with stock 75ohm termination providing fixed gain amplification with 2 channels for Video RF and HiFi RF.

[ADA4857 KoFi](https://ko-fi.com/s/757bc4adbd) / [ADA4857 PCBway](https://www.pcbway.com/project/shareproject/ADA4857_Amplifyer_08b179d9.html)


## AD8367


> [!NOTE]
> The AD8367 is no longer recommended as the input termination is internal to the IC, making it hard to modify to suit and match impedance for a VCR and the default 200ohm is often not optimal on all decks, if having issues please use the ADA4857 instead.


> [!CAUTION]  
> The AD8367 boards are 3-5v range only if voltage is 6-12v+ a buck boost converter or regulator to lower the voltage will be required.
> Jumper configuration in automatic gain mode "AGC" is both pairs with jumpers as shown in image.

[AD8367 Pot-less AliExpress Link](https://www.aliexpress.com/item/32860308324.html) / [AD8367 with Pot AliExpress Link](https://www.aliexpress.com/item/1005003457407163.html?) / [4.5v AA Battery Holder](https://www.aliexpress.com/item/4001194487990.html) / [Wiki Setup Link](https://github.com/tandersn/cxadc-hw-mod/wiki/AD8367-RMS-Setup)


## Duel Synchronised ADC CX Cards "Clockgen Mod"


[Clockgen mod simplified wiki](Clockgen-Mod)

- Software Defined Crystal Rate
- Hardware Synchronised Multi-Card Capture
- Hardware Synchronised Linear/Baseband Audio Capture

The most advanced mod available today, using an external crystal to generate the clock source we can have drift free capture with 2-4 CX Cards and audio feeds.

This allows duel channel video formats such as Betacam to be captured, or Video FM + HiFi FM + Linear for many other formats like VHS or Betamax.

Possible thanks to [cxadc-clock-generator-audio-adc](https://gitlab.com/wolfre/cxadc-clock-generator-audio-adc) By Rene Wolf

External crystal timing via 2 additional PCB boards, a Jig with an SMA and Mainboard has allowed for under 50USD multi card sync, using 2 or more CX Cards alongside a extra input for synchronised Linear/Reference audio capture also has an extra input for headswiching timing signals.


- [Raspberry Pi Pico](https://www.raspberrypi.com/products/raspberry-pi-pico/) as the interface and control board.

- [Adafruit Si5351A](https://www.adafruit.com/product/2045) for generating the shared clock source with 5 potential inputs.

- [PCM1802](https://www.ti.com/product/PCM1802) ADC for L/R input Linear/HiFi audio capture.

<img src="assets/cxadc-clockgen-mod/Clockgen_Complete_Gen_2_Sony_ILCE-7RM3_2025.01.18_22.44.29.jpg" width="500" height="">

Audio inputs and head switch input is on a dedicated bracket you can 3D print or drill a metal one this example is from the [kofi store](https://ko-fi.com/s/fda0b0569f).

<img src="assets/cxadc-clockgen-mod/Clockgen_Card_Back_Sony_ILCE-6000_2024.12.01_02.25.52.jpg" width="500" height="">

<img src="assets/images/Hardware/Clockgen_CX_Card_Heatsync_Sony_ILCE-6000_2024.12.01_02.24.45.jpg" width="400" height="">

Audio inputs and head switch input is on a dedicated bracket you can 3D print.


<img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.15_21.49.25.jpg" width="267" height=""><img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.02_01.54.38.jpg" width="600" height="">


Clock Speed & Audio is controlled by Alsamixer.


<img src="assets/images/Hardware/device-cxclock-alsamixer-debugmute.png" width="600" height=""><img src="assets/images/Hardware/device-cxclock-alsamixer.png" width="600" height="">


Synchronised capture from all devices is done via script's or vhs-capture-server. 

<img src="assets/cxadc-clockgen-mod/cxadc-sync-capture.gif"  width="500" height="">


## DomesDay Duplicator (DdD)


[DomesDay Duplicator Docs](https://github.com/happycube/ld-decode/wiki/Domesday-Duplicator)

The primary single ADC channel 40msps 10-bit capture device for the decode projects.

DE0-Nano FPGA / FX3 USB 3.0 Board

- TI ADS825 ADC
- OPA690 OP-AMP
- Selectable 4 Position DIP gain control

<img src="assets/images/Hardware/DdD-Sony-ILCE-7RM3-2023.02.02-10.26.22.PNG" width="400" height="">

<img src="assets/images/Hardware/DdD-Rev3-CX-White-Sony-ILCE-7RM3-2022.12.20-21.54.48.png" width="400" height="">

<img src="assets/images/Hardware/DdD-OPA690-Sony-ILCE-6000-2023.03.09-01.56.59.jpg" width="350" height="">


## RTLSDR


[RTLSDR Wiki Page](https://github.com/oyvindln/vhs-decode/wiki/RTLSDR)

Used for [HiFi-Decode](003-Audio)

<img src="assets/images/Hardware/RTLSDR-3rd-Party-Sony-ILCE-7RM3-2023.03.04-22.25.45.jpg" width="500" height="">

Pictured Order: TNC Male to SMA Male / TNC Female to SMA Male / BNC Male to SMA Male / BNC Female to SMA Male / [Nooelec RTL-SDR v5](https://www.amazon.co.uk/dp/B01HA642SW/)


## MISRC - Multi Input Simultaneous Raw RF Capture


Formerly called adc_usb3 / **SMIRF** - Simultaneous Multi Input RF Capture. - [DD86 Discord](https://discord.com/channels/665557267189334046/676084498097766451/1176979162536366111)

[GitHub](https://github.com/Stefan-Olt/MISRC) / [GitHub Wiki](https://github.com/Stefan-Olt/MISRC/wiki)


Price estimates PCB: 20-30USD / Parts 100-150USD (Global Direct Fab Pricing)

- [V1.5 development board order](https://www.pcbway.com/project/shareproject/MISRC_Multi_Input_Simultaneous_Raw_RF_Capture_Rev_1_0_998c1a4f.html) (PCB + Assembly is around 260-280USD)
- [Tang Nano 20k Order](https://s.click.aliexpress.com/e/_DcwBOX3)
- [MS2130 Order](https://s.click.aliexpress.com/e/_DBaBiOp)
- [Tang Nano Adapter Order](https://ko-fi.com/s/617b72ab2c)

Features:

- Simple Firmware Flashing
- Simple CLI Capture app
- Real-Time FLAC compression support
- CVBS RAW capture support

Hardware:

- Tang Nano 20k FPGA (buffer + sends data over YUV)
- MS2130 RAW HDMI Data capture (takes raw YUV data)
- External Clock Source Output
- 6 Extra Aux inputs for audio ADC modules etc
- Duel ADC / Duel Input
- Physically adjustable input filters
- 2 Channel 12-Bit, 40msps sampling (upto 65msps with IC replacement)
- AD8138 Driver, Op-Amp / SN74ls541 Buffer / AD9235 ADC


### Visual History


| Revision         | Image                                                                                                                | Notes                                                                                                |
| ---------------  | -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 1.0 or 0.0.6     | <img src="assets/images/Hardware/MISRC-v0.0.5-Transparent-Hand-Soldered.png" width="500" height="">                  | Base development version. - (Nov 2023)                                                               |
| 1.5              | <img src="assets/images/Hardware/MISRC_v1.5_Tansparnt_Sony_ILCE-7RM3_2024.06.07_14.30.14.png" width="500" height=""> | Updated BOM and BNC/SMA pads for RF inputs.                                                          |
| 2.0              | <img src="assets/images/Hardware/MISRC_v2.0_Frontside_27.04.2024.jpeg" width="500" height="">                        | Added 1x PCM1802 and 2x RCA for L/R audio inputs DIPs modifyed.                                      |
| 2.1              | <img src="assets/images/Hardware/MISRC_v2.1_Topside_2024_07_09_at_22.23.07.png" width="500" height="">               | Added 2x PCM1802 and 4x RCA for duel L/R audio inputs, DIPS restored to orignal to confrom PCB size. |
| 1.5a + Tang Nano | <img src="assets/images/Hardware/MISRC_V1.5_Tang_Nano_20k_Sony_ILCE-7RM3_2024.10.21_03.14.08-Small.png" width="500" height="">                | FX3 Now replaced for the Tang Nano 20k + MS2130 workflow. - (Oct 2024)     |


> Image Credit, 1.0 Stefan O, 1.5 Harry Munday, 2.0 Peppi001, 2.1 dhw

This is an in-development device, if you would like to help the fund development and test batches please head over to [Donations](Donations).


# Currently Being Standardised


## Hsdaoh Method


[Hsdaoh GitHub](https://github.com/steve-m/hsdaoh)

These are 2 part solutions built around sending data over YUV to inexpensive [MS2130](https://s.click.aliexpress.com/e/_DFxOYDT) or [MS2131](https://s.click.aliexpress.com/e/_DdmlkOH) capture cards, then unpacking and or FLAC compressing said files on system.

[Tang Nano](https://github.com/steve-m/hsdaoh-fpga) / [Pi RP2350](https://github.com/steve-m/hsdaoh-rp2350) - have both been verified working with this workflow with [AD9226](https://s.click.aliexpress.com/e/_DECiwlb) 12-bit 65msps boards. 

<img src="assets/images/Hardware/Hsdaoh-TangNano-20k-2x-AD9226.jpg" width="400" height=""><img src="assets/images/Hardware/Hsdaoh-RP2350-AD9226.jpeg" width="253" height="">

> Image Credit Steve-M / Metropolis

<img src="assets/images/Hardware/Hsdaoh-RP2350-AD9226-PCM1802.jpeg" width="400" height="">

> Image Credit Sev 


# Off-Shelf SDRs


## RX888 MKII / RX-888 MKII 


<img src="assets/images/Hardware/RX888-MKII-2.jpg" width="317" height=""><img src="assets/images/Hardware/RX888-MK-II-Internals.jpg" width="400" height="">


LTC2208 ADC - 16-Bit, 130Msps

CYUSB3014

USB 3.0

Limited capture software support

[Taredown & Performance](https://elekitsorparts.com/some-truths-about-rx-888-mk2-sdr/)

[Info](https://www.sdr-radio.com/rx-666) / [AliExpress (Global/MSRP)](https://www.aliexpress.com/item/1005003963199464.html) / [Amazon UK](https://www.amazon.co.uk/Jeanoko-Software-Defined-Receiver-Transceivers/dp/B09TNHTGGG) / [Amazon US](https://www.amazon.com/Software-Receiver-Aluminum-Enclosure-1kHz%E2%80%9164Mhz/dp/B09FB425CQ/)

Limited Linux Support, developing slowly, working windows support more testing and testers required.


## HackRF One 


[Original](https://greatscottgadgets.com/hackrf/one/) / [AliExpress Clone](https://www.aliexpress.com/item/1005003422032409.html?)

<img src="assets/images/Hardware/SDR_HackRF_one_PCB.jpg" width="400" height="">

<img src="assets/images/Hardware/PORTAPACK-de-ltima-versi-n-con-HACKRF-ONE-reloj-TCXO-de-0-5ppm-carcasa-de-metal.jpg" width="300" height="">


The original has been used by several members for testing but the clones that are under half the price.

WARNING - RF Input filter is too high, can't capture Video RF directly.


## RSP1 / MSI-SDR / Msi2500 / Msi001


[RSP1 RF Capture & Decoding](RSP1)

8-bit 20msps ADC

<img src="assets/images/Hardware/RSP1_Web_Sony_ILCE-7RM3_2024.01.27_13.26.25.png" width="600" height="">

> Image Credit: Harry Munday 

<img src="assets/images/Hardware/RSP1-SDR.jpg" width="200" height="">

There is two main physical versions, the physical multi input and the compact DIP switch configurable ones.

[AliExpress Compact DIP Bare](https://s.click.aliexpress.com/e/_oDhcFUn) / [AliExpress Compact DIP With Shell](https://s.click.aliexpress.com/e/_omtFVOj)

[Extensive Docs](https://github.com/EndlessEden/msiSDR/commit/b96ffa89716914aed1496883bd6110a02c6373cc)

https://revspace.nl/Msi2500SDR

https://www.jotrin.com/product/parts/MSI001

[Follow The Original Discussion On Discord](https://discord.com/channels/665557267189334046/665834485975351307/1131763326624468992)

[07.08.2023 Continued Discussion On Discord](https://discord.com/channels/665557267189334046/665834485975351307/1138198002822037504)

[20.10.2024 Notes about C++ IQ to PCM converter](https://discord.com/channels/665557267189334046/937022500741730394/1297732926494081106)


### Notes

The msi2500 is a variable bit (8 to 14 bit) ADC and DSP with USB interface. (See: msi2500-BlockDiagram.jpg)

The result is:
a range from 10 kHz to 1 GHz (with a hole at 250-400 MHz)
a bandwidth of up to 10 MHz,

MSPS from 2 to 6 MHz  (14-bit)
MSPS from 6 to 8 MHz  (12-bit)
MSPS from 8 to 9 MHz  (10 bits)
MSPS from 9 to 10 MHz (8 bits)

With a SNR of 60 dB.


## ThunderScope 


One of the most early open-source ADCs eyed by the members of the decode projects during the early hifi days.

[GitHub](https://github.com/EEVengers/ThunderScope) / [CrowdSupply](https://www.crowdsupply.com/eevengers/thunderscope) / [Discord Server](https://discord.gg/pds7k3WrpK)

<img src="assets/images/Hardware/Thunderscope-PCIe-1.jpg" width="400" height="">

<img src="assets/images/Hardware/Thunderscope-TB4-Front.jpg" width="375" height=""><img src="assets/images/Hardware/Thunderscope-TB4-Back.jpg" width="400" height="">


## Hantek Oscilloscopes


<img src="assets/images/Hardware/Hantek-PSO2020.JPG" width="375" height="">

[HanTek SDR](https://github.com/steve-m/sigrok-firmware-fx2lafw) / [First Discord Notation](https://discord.com/channels/665557267189334046/782578245408653313/1195292273013948466)

PSO2020 [Wiki](https://sigrok.org/wiki/Hantek_PSO2020) / [AliExpress](https://s.click.aliexpress.com/e/_oDcUFmb)

This mod forces direct stream 8-bit 30MSPS capture over the FX2 USB interface. 

[Cypress FX2](https://www.infineon.com/cms/en/product/universal-serial-bus/usb-2.0-peripheral-controllers/ez-usb-fx2lp-fx2g2-usb-2.0-peripheral-controller) / [AD9288](https://www.analog.com/media/en/technical-documentation/data-sheets/AD9288.pdf)

Software;

`sigrok-firmware-fx2lafw` with `librtlsdr` modified for continuous write mode.

This can also apply to the 6022BE a duel input BNC Oscilloscope.


# Page End 


Next Page [RF Capture Guide](RF-Capture-Guide)

Previous Page [Hardware Installation Guide](Hardware-Installation-Guide)
