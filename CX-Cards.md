# What is a CX Card?


Conexant CX2388x-xx lis an 2002 era PCI-based chip line-up, today found with a PCIe bridge chip (Asmedia or ITE) in the 1x PCIe desktop card form factor.

With [CXADC](https://github.com/happycube/cxadc-linux3/) it becomes an powerful 28-40msps 8-bit Analogue to Digital Converter!

<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-Frount-High-Res-Scaled-2022.12.21.png" width="500" height="">


> CX White (CX23883-39) S-Video/RCA input.


# CXADC Driver & CX Card Wiki


This page has overview information, for more in-depth information on the driver and cards click the links below.

- [Linux Driver](https://github.com/happycube/cxadc-linux3/) - Software Installation & Usage
- [Wiki](https://github.com/happycube/cxadc-linux3/wiki/) - Detailed Hardware Information
- [Windows Driver](https://github.com/JuniorIsAJitterbug/cxadc-win) - Windows Driver of CXADC

> [!NOTE]
> The CXADC driver now supports up to 256 cards, so setups can be scaled as much as you need, and external timing sources allow it to do clock locked sampling of different signals in the same deck, so zero hardware audio/video drift issues.


# Where do I buy a CX Card?


> [!NOTE]
> It appears, vendors that had CX23881 in there listing are now shipping the newer and better current [White CX25800](https://github.com/happycube/cxadc-linux3/wiki/Types-Of-CX-Cards) type cards and have not updated there listing titles at all so assume you will get such!

Current CX White CX25800 Card Order Links [Link 1](https://s.click.aliexpress.com/e/_DBXJ7Cl) / [Link 2](https://s.click.aliexpress.com/e/_DBBRKPR) / [Link 3](https://s.click.aliexpress.com/e/_Dkhwebf) (16~30 USD)


**Why PCIe 1x Cards and not any old PCI card?**

Standardised hardware makes it easier to support the software/hardware interoperability for RF Capture. A standardised PCB layout, with predictable and dependably similar performance, allows for easy modification, standardised guides, and sample comparison.


## Should I buy more than one card?


If you have a multichannel format **yes** upto 3 cards, if you have a signal channel format **possibly no**.

------------

### Single channel formats


- For Video8/Hi8/LaserDisc PAL & NTSC (Betamax NTSC is also combined signal) 

1 physically single path for Video RF & HiFi RF capture.

You will only need one card for Video/HiFi FM RF capture, but will benefit from a 40mhz crystal mod if you don't go got the clockgen mod. 

---------

- For SMPTE-A/B/C to 2" Quaduplex 

You only need one card for Video RF, but you will need a [clockgen mod](Clockgen-Mod) setup which has a standard audio ADC for capturing the baseband (linear), audio or timecode tracks which are line-level.


------------

### Multi-Channel formats


2 physically separate paths for Video RF & HiFi RF audio capture, ideal to setup with a [clockgen mod](Clockgen-Mod) setup. 

- VHS/SVHS & (Betamax PAL) - Video & HiFi.
- Betacam/Betacam SP/MI/MII/W-VHS - These have dual video channel track capture + HiFi Audio & possibliy Linear Audio. 

------------


# Cables & Adaptors


On the white card without physical modification, it's recommended to use the **S-Video port (Luma or Y signal pin and ground) for FM RF signal capture** if you wish to not solder your own cables or modify the card in any way, but C31 removal mod is encouraged.

- [S-Video to BNC Y/C Male](https://s.click.aliexpress.com/e/_DkPPsFH)
- [S-Video to BNC Y/C Female](https://s.click.aliexpress.com/e/_Dei2zIP)
- [S-Video to BNC Male](https://s.click.aliexpress.com/e/_DBnzBM7)
- [RCA to BNC](https://s.click.aliexpress.com/e/_DneXjbZ)


# How to Improve CX Cards


## YouTube Modification Video


- [YouTube](http://www.youtube.com/watch?feature=player_embedded&v=O8pYwFwY9VY) / [Odysee](https://odysee.com/@vhs-decode:7/CX-Cards-Basic-Modification-Guide-2023:3)

<a href="http://www.youtube.com/watch?feature=player_embedded&v=O8pYwFwY9VY" target="_blank">
 <img src="assets/images/video-thumbnails/CX-Card-Modification-1-2023.PNG" alt="Watch the video" width="500" height="" border="" />
</a>


## External Amplification


The CX chips have an internal digital gain amplifier, which if used, can generate unwanted self noise. To mitigate this, you may use an external amplifier to increase the amplitude before it gets to the card, this can also compensate for longer cabling if unavoidable.

An amplifier is an affordable way to negate the issue and is a soft mod (via SMA cables soldered internally or soldered directly to bulkheads mounted on your VCR) to the capture chain in most setups for tape formats, and can even be powered by a VCRs internal 5V or 12V connections.

The ADA4857 board also provides a way to better match the impedance of the test point and put less load on it. The cx card by default is designed around capturing composite video signals with stronger signal levels which is not optimal and the extra load on the vcr amplifier caused by this can also potentially lead to some distortion on the output or other issues. (Analog video transmission is designed around 75 ohm impedance load).

| (Current) [ADA4857](https://gitlab.com/wolfre/vhs-rf-amp-ada4857) Dual Channel Amplifier   | (Old) [AD8367](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8367.pdf) AGC Amplifier               |
| -------------------------------------------------------------------------------------------| ---------------------------------------------------------------------------------------------------------------------------|
| <img src="assets/images/Hardware/AD8367-Amplifyer-Breakdown-v1.png" width="400" height=""> | <img src="assets/images/Hardware/Analog-Devices-ADV8367-RMS-Sony-ILCE-6000-2023.03.08-21.19.49.JPG" width="400" height=""> |


## ADA4857


The dual channel ADA4857 IC based amplifier, board has been designed to work well with the high impedance output from a wide range of VCR head amplifiers, ideal for CX Card based setups with stock 75ohm termination providing fixed gain amplification.


> [!TIP]
> Do not use PCBway for less than 5 unit orders, you will pay 3 times more than KoFi for a single built amplifier. 

Order Links: [ADA4857 KoFi](https://ko-fi.com/s/757bc4adbd) & [ADA4857 PCBway](https://www.pcbway.com/project/shareproject/ADA4857_Amplifyer_08b179d9.html)

> [!TIP]
> If being used externally with a Sony 8mm Camcorder for example, you may want to use a small 12v 9ah standard lead-acid battery these are fairly common & cheap but also produce pure DC power and will last over a day of capturing before requiring a recharge or swap out. 


## AD8367


> [!NOTE]
> The AD8367 is no longer recommended as the input termination is internal to the IC, making it hard to modify to suit and match impedance for a VCR and the default 200ohm is often not optimal on all decks, if having issues please use the ADA4857 instead.


> [!CAUTION]  
> The AD8367 boards are 3-5v range only if voltage is 6-12v+ a buck boost converter or regulator to lower the voltage will be required.
> Jumper configuration in automatic gain mode "AGC" is both pairs with jumpers as shown in image.

Order Links: [AD8367 with Pot AliExpress Link](https://s.click.aliexpress.com/e/_DkNkmkT) / [4.5v AA Battery Holder](https://s.click.aliexpress.com/e/_DdvAVK3)


# Cooling Mod 


Features:

- Improved operating stability

<img src="assets/images/Hardware/Clockgen_CX_Card_Heatsync_Sony_ILCE-6000_2024.12.01_02.24.45.jpg" width="345" height="">


Adding a 40x40mm heatsink is recommended, you may mount a fan or place a external fan to provide airflow, please check spacing in your PC case.

Faster sampling data output = more heat = shorter hardware life and possible loss of capture data due to overheating.

File the heat sink's mounts down, so as not to touch board components. Secure the heat sink & fan unit onto the chip. Do NOT forget to use thermal paste and/or thermal pad on the heat sink, putting tape around the metal is also a good idea but be sure not to obstruct the chip.

> [!TIP]  
> Silicone sealant is recommended over hot glue for affixing heatsyncs to the cards, due to the risk of melting, and ease of removal without damaging parts unlike epoxy. 

Requirements: 

- [Soldering Iron with Bevel/Chisel Tip, Flux, 60/40 Solder](Hardware-Installation-Guide#helpful-videos-for-absolute-beginners)
- [40x40mm heat sync & fan](https://s.click.aliexpress.com/e/_Dl2d1Aj) 
- [Thermal Pad](https://s.click.aliexpress.com/e/_DkM0oAn) / [Thermal Paste](https://s.click.aliexpress.com/e/_DFBt7GX)
- [Silicone Glue](https://s.click.aliexpress.com/e/_DeHcwj1)


# C31 Removal 


> [!WARNING]  
> Move C31 to pad C16 if using a cards 3rd connector pads, some cards may now have 3rd hole openings on the brackets and are suitable for this.

Features:

- Improved signal-to-noise ratio (SNR)

<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-C31-Removed-Sony-ILCE-7RM3-2023.05.13-13.23.54.jpg"  width="400" height="">


> [!NOTE]  
> The label on the white card picture above these cards have a bridging capacitor on pad C31 this bridges the two input pads for RCA/BNC connectors, and causes worse captures due to adding signal reflections.

It's best to always remove either with a iron tap both sides then lightly pressure from one side to knock it off the 2 pads its soldered to, or remove with a gentle twist with tweezers/pliers.


## RCA to BNC Replacement


> [!WARNING]  
> Move C31 to pad C16 if using a cards 3rd connector pads, some cards may now have 3rd hole openings on the brackets and are suitable for this.

Features:

- Improved physical connection (Secure locking BNC)

<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-BNC-Mod-Sony-ILCE-7RM3-2023.05.13-13.47.03.jpg"  width="400" height="">


With de-soldering and a pair of flush cutters, you can replace the RCA connector and or add another input with BNC which is a lot more reliable and flexible than RCA.

Can I just use the un-populated pad? Yes! Just get a drill bit and make a new hole on the bracket. 

[AliExpress 1](https://s.click.aliexpress.com/e/_DESK6C7) / [Amazon US](https://www.amazon.com/dp/B07F9WN3CJ) / [Amazon UK](https://www.amazon.co.uk/dp/B07F9WN3CJ/) / [Walmart Canada](https://www.walmart.ca/en/ip/PRD5NERLGP00LEU) / [OEM DOSIN-801-0073](https://www.lcsc.com/product-detail/RF-Connectors-Coaxial-Connectors_dosinconn-DOSIN-801-0073_C5155164.html)

> [!TIP]  
> Use some low-melt solder such as ChipQuick or 70c casting solder, can be used to flow onto the RCA connector pads to remove it in one peice easily with pliers. 


# Clockgen Mod


Features:

- Improved capture workflow (capture server)
- Software Defined Crystal Rate 20/28/40/50mhz modes (40mhz is optimal)
- Hardware Synchronised Multi-Card Capture (shared clock source)
- Audio ADC for Synchronized Baseband (Linear or Decoded HiFi from device) Audio Capture

- [Dedicated Wiki Page](https://github.com/oyvindln/vhs-decode/wiki/Clockgen-Mod)

<img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.15_21.49.25.jpg" width="267" height=""><img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.02_01.54.38.jpg" width="600" height="">

The most advanced mod available today, using an external crystal timing source we can have drift free capture with 2-4 CX Cards and audio feeds.


This allows duel channel video formats such as Betacam to be captured, or Video FM + HiFi FM + Linear for many other formats like VHS or Betamax.

External crystal timing via 2 additional PCB boards, a Jig with an SMA and mainboard has allowed for under 50USD multi card sync, using 2 or more CX Cards alongside an extra input for synchronised Linear/Reference audio capture also has a extra input for head switching timing signals.

- [Raspberry Pi Pico](https://s.click.aliexpress.com/e/_DDZsAcj) as the interface and control board.
- [Adafruit Si5351A](https://s.click.aliexpress.com/e/_DFP2LoB) for generating the shared clock source with 5 potential inputs.
- [PCM1802 PCB](https://s.click.aliexpress.com/e/_DnDNSCj) ADC for L/R input baseband Linear or HiFi audio capture.


<img src="assets/cxadc-clockgen-mod/Clockgen_Complete_Gen_2_Sony_ILCE-7RM3_2025.01.18_22.44.29.jpg" width="500" height="">

Audio inputs and head switch input is on a dedicated bracket you can 3D print or drill a metal one this example is from the [kofi store](https://ko-fi.com/s/fda0b0569f).

<img src="assets/cxadc-clockgen-mod/Clockgen_Card_Back_Sony_ILCE-6000_2024.12.01_02.25.52.jpg" width="500" height="">

<img src="assets/images/Hardware/Clockgen_CX_Card_Heatsync_Sony_ILCE-6000_2024.12.01_02.24.45.jpg" width="400" height="">

Clock Speed rate (20/28/40/50 modes) is controlled by a CLI application per card. 

<img src="assets/images/Hardware/device-cxclock-alsamixer-debugmute.png" width="600" height="">

<img src="assets/images/Hardware/device-cxclock-alsamixer.png" width="600" height="">


# LaserDisc Users Mods


For Laserdisc capture you may want to use the LPF mod (low pass filter) and more information can be read in greater details on Tony's wiki that covers mods and amplifier modding to optimise for LaserDisc only use. 

- [Tony's CX Hardware mod wiki](https://github.com/tandersn/cxadc-hw-mod/wiki)


# Crystal Mod - (5-25USD)


> [!CAUTION]  
> Now considered legacy due to the clockgen mod providing a more flexible workflow, for all but LaserDisc, video8/Hi8 tapes which are all "HiFi" only being true single RF channel capture formats.

[Generic 40mhz Fundamental](https://s.click.aliexpress.com/e/_DCCvw4L)

`ABRACON ABLS2-40.000MHZ-D4YF-T` [Digikey](https://www.digikey.co.uk/en/products/detail/abracon-llc/ABLS2-40-000MHZ-D4YF-T/2001514) / [Farnell](https://uk.farnell.com/abracon/abls2-40-000mhz-d4yf-t/crystal-40mhz-18pf-smd/dp/1885232) (can be sourced from most vendors)

Features:

- Increased Sampling Speed
- Increased Signal to Noise

> [!NOTE]  
> CX Cards can go up-to 57Mhz on some cards, with 48Mhz being possible on most white card variants with 40Mhz being the standard choice as it's the most optimal SNR (Signal to Noise) wise for the ADC. 


<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-Crystal-Sony-ILCE-7RM3-2023.05.13-13.23.26.jpg"  width="500" height="">


This simple "cheep and dirty" modification is just replacing the stock crystal with a soldering iron, an instant drop-in upgrade to `40msps 8-bit capture` or `20msps 16-bit capture`, though the CX2388x-xx cards are made for upto 54mhz crystal support in testing 40mhz is generally achievable by any card and matches the DomesDayDuplicator, this also improves the SNR of the CX Chips.

This mod makes the cards ideal for Video8/Hi8/SVHS/ED-Beta/SMPTE 1" & LaserDisc capture on a budget.


> [!CAUTION]  
>  Adding a 40mm heat sync & an direct fan or pointed at fan for extra airlfow is also recommended more data = more heat = shorter hardware life and possible loss of capture data.

> [!NOTE]  
> Not all crystals are perfect and some can be defective and dramatically out of spec, so It's recommended to order a few. 


# Page End


- [CXADC Readme](https://github.com/happycube/cxadc-linux3/)
- [CXADC Wiki](https://github.com/happycube/cxadc-linux3/wiki/)