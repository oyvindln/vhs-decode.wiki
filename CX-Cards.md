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
> It appears, vendors that had CX23881 in there listing are now shipping the newer and better current [White CX25800](https://github.com/happycube/cxadc-linux3/wiki/Types-Of-CX-Cards) type cards and have not updated there listing titles at all so assume you will get either or. 

Current CX White CX25800 Card Order Links [Link 1](https://s.click.aliexpress.com/e/_c4KEeAvz) / [Link 2](https://s.click.aliexpress.com/e/_c4CPXZHJ) / [Link 3](https://s.click.aliexpress.com/e/_c3unHLtX) (16~30 USD)


**Why PCIe 1x Cards and not any old PCI card?**

Standardized hardware makes it easier to support the software/hardware interoperability for RF Capture. A standardized PCB layout, with predictable and dependably similar performance, allows for easy modification, standardized guides, and sample comparison.


## Should I buy more than one card?


If you have a multichannel format **yes** upto 3 cards, if you have a signal channel format **possibly no**.

------------

### Single channel formats


- For Video8/Hi8/LaserDisc PAL & NTSC (Betamax NTSC is also combined signal) 

1 physically single path for Video RF & HiFi RF capture.

You will only need one card for Video/HiFi FM RF capture, but will benefit from a 40MHz crystal mod if you don't go got the clockgen mod. 

---------

- For SMPTE-A/B/C to 2" Quaduplex 

You only need one card for Video RF, but you will need a [clockgen mod](Clockgen-Mod) setup which has a standard audio ADC for capturing the Linear (baseband) audio or timecode tracks which are line-level.


------------

### Multi-Channel formats


2 physically separate paths for Video RF & HiFi RF audio capture, ideal to setup with a [clockgen mod](Clockgen-Mod) setup. 

- VHS/SVHS & (Betamax PAL) - Video & HiFi.
- Betacam - These have dual video channel track capture & Linear Audio. 
- Betacam SP/MI/MII/W-VHS - These have dual video channel track capture ++ HiFi Audio & also Linear Audio. 

------------


# Cables & Adaptors


On the white card without physical modification, it's recommended to use the **S-Video port (Luma or Y signal pin and ground) for FM RF signal capture** if you wish to not solder your own cables or modify the card in any way, but C31 removal mod is encouraged.

- [S-Video to BNC Y/C Male](https://s.click.aliexpress.com/e/_DkPPsFH)
- [S-Video to BNC Y/C Female](https://s.click.aliexpress.com/e/_Dei2zIP)
- [S-Video to BNC Male](https://s.click.aliexpress.com/e/_DBnzBM7)
- [RCA to BNC](https://s.click.aliexpress.com/e/_c4r7rvIJ)


# How to Improve CX Cards


## GUI Capture

Thanks to [MISRC GUI](https://github.com/harrypm/MISRC-GUI) shifting to a universal design supporting all operating systems and hardware across the decode projects, CX Cards with the Clockgen mod now have a fully working GUI for RF/Audio to level 8 FLAC directly.

- Realtime RF & CVBS Preview
- Realtime audio monitoring
- Realtime DC offset and amplitude feedback
- Record timer controls. 

<img src="assets/cxadc-clockgen-mod/MISRC_GUI_2026_Clockgen.png" width="600" height="">

> [!NOTE]  
> Ch3 is used as headswitch input, it can also be used as a sync/trigger source.

> [!CAUTION]  
> MISRC GUI requires that the CXADC driver has correct group permissions, if not set correctly cards will not be detected outside of running the GUI in SUDO mode.


## YouTube Modification Video


- [YouTube](http://www.youtube.com/watch?feature=player_embedded&v=O8pYwFwY9VY) / [Odysee](https://odysee.com/@vhs-decode:7/CX-Cards-Basic-Modification-Guide-2023:3)

<a href="http://www.youtube.com/watch?feature=player_embedded&v=O8pYwFwY9VY" target="_blank">
 <img src="assets/images/video-thumbnails/CX-Card-Modification-1-2023.PNG" alt="Watch the video" width="500" height="" border="" />
</a>


## External Amplification


The CX chips have an internal digital gain amplifier, which if used, can generate unwanted self noise. 

To mitigate this, you may use an external amplifier to increase the amplitude before it gets to the card, this can also compensate for longer cabling if unavoidable.

An [ADA4857 amplifier](Amplifier-Setup-Guide) is an affordable way to negate the issue and is a soft mod (via SMA cables soldered internally or soldered directly to bulkheads mounted on your VCR) to the capture chain in most setups for tape formats, and can even be powered by a VCRs internal 5~18V DC power connections.

| The [ADA4857](Amplifier-Setup-Guide) Dual Channel Amplifier                                |
| ------------------------------------------------------------------------------------------ |
| <img src="assets/images/Hardware/AD8367-Amplifyer-Breakdown-v1.png" width="400" height=""> |

The ADA4857 board provides a way to better match the impedance of the test point and put less load on it, instead of the `100~200Ohm` input on some off-shelf boards (which were used in some early capture setups with varied results) you can set a much more ideal range of `10~40 kOhm` for the input impedance with cheap 0805 SMD resistor parts, is just a day of adjust up and adjust down test captures until the picture's SNR stops changing. 

The CX Card by default is designed around capturing composite video, so is intended for use with signals with stronger 1~2vpp range with a 75 Ohm load which is not optimal and the extra load on the vcr amplifier caused by this can also potentially lead to some distortion on the output, so an amplifier limiting the signal on input then sending out a 75 Ohm 1.5vpp one is very comfortable for the CX Cards or even newer cards like the [MISRC](https://github.com/Stefan-Olt/MISRC).

> [!TIP]
> Do not use PCBway for less than 5 unit orders, you will pay 3 times more than KoFi for a single built amplifier. 

Order Links: [ADA4857 KoFi](https://ko-fi.com/s/757bc4adbd) & [ADA4857 PCBway](https://www.pcbway.com/project/shareproject/ADA4857_Amplifyer_08b179d9.html)

> [!TIP]
> If being used externally with a Sony 8mm Camcorder for example, you may want to use a small 12v 9ah standard lead-acid battery these are fairly common & cheap but also produce pure DC power and will last over a day of capturing before requiring a recharge or swap out. 


# Cooling Mod 


Features:

- Improved operating stability

<img src="assets/images/Hardware/Clockgen_CX_Card_Heatsync_Sony_ILCE-6000_2024.12.01_02.24.45.jpg" width="345" height="">

> Faster sampling data output = more heat = shorter hardware life and possible loss of capture data due to overheating dropping captured samples.

Adding a 40x40mm heatsync is recommended, you may mount a fan or place a external fan to provide airflow, please check spacing in your PC case to not break the height limit of a single slot or you may have issues with 2 cards next to each other. 


To secure the heatsink's onto the chips, after cleaning the cards and applying an thermal pad to them or blobs of thermal paste to chips, use 4/6 blob's of silicone on each corrner. 

> [!CAUTION]  
> Putting tape around the outside areas of chips is recommended if not using a 40x85mm thermal pad and or conformal coating on the cards. This prevents shorting anything with metal heatsyncs. 

> [!TIP]  
> Silicone sealant is recommended over hot glue for affixing heatsink's to the cards, due to the risk of melting, and ease of removal without damaging parts unlike epoxy. 

Requirements: 

- [Soldering Iron with Bevel/Chisel Tip, Flux, 60/40 Solder](Hardware-Installation-Guide#helpful-videos-for-absolute-beginners)
- [40x40mm heat sync & fan](https://s.click.aliexpress.com/e/_c3qGk0Yr) 
- [Thermal Pad 85x45](https://s.click.aliexpress.com/e/_DkM0oAn) / [Thermal Paste](https://s.click.aliexpress.com/e/_c4Ft66lv)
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


> [!TIP]  
> Use some low-melt solder such as ChipQuick or 70c casting solder, can be used to flow onto the RCA connector pads & crystal pads to remove it in one piece easily with pliers/tweezers. 

> [!TIP]  
> Move C31 to pad C16 if using a cards 3rd connector pads, some cards may now have 3rd hole openings on the brackets and are suitable for this.

Features:

- Improved physical connection (Secure locking BNC)
- Wider Range of higher quality cables
- Keeps in-line with standard deck RF tapping.

<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-BNC-Mod-Sony-ILCE-7RM3-2023.05.13-13.47.03.jpg"  width="400" height="">


With de-soldering and a pair of flush cutters, you can replace the RCA connector and or add another input with BNC which is a lot more reliable and flexible than RCA.

Can I just use the un-populated pad? Yes! Just get a drill bit and make a new hole on the bracket. 

[AliExpress 1](https://s.click.aliexpress.com/e/_DESK6C7) / [Amazon US](https://www.amazon.com/dp/B07F9WN3CJ) / [Amazon UK](https://www.amazon.co.uk/dp/B07F9WN3CJ/) / [Walmart Canada](https://www.walmart.ca/en/ip/PRD5NERLGP00LEU) / [OEM DOSIN-801-0073](https://www.lcsc.com/product-detail/RF-Connectors-Coaxial-Connectors_dosinconn-DOSIN-801-0073_C5155164.html)


# Clockgen Mod


> [!TIP]  
> Use some low-melt solder such as ChipQuick or 70c casting solder, can be used to flow onto the RCA connector pads & crystal pads to remove it in one piece easily with pliers/tweezers. 

Features:

- Improved capture workflow (capture server)
- Software Defined Crystal Rate 20/28/40/50MHz modes (40MHz is optimal)
- Hardware Synchronized Multi-Card Capture (shared clock source)
- Audio ADC for Synchronized Baseband (Linear or Decoded HiFi from device) Audio Capture

- [Dedicated Wiki Page](https://github.com/oyvindln/vhs-decode/wiki/Clockgen-Mod)

<img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.15_21.49.25.jpg" width="267" height=""><img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.02_01.54.38.jpg" width="600" height="">

The most advanced mod available today, using an external crystal timing source we can have drift free capture with 2-4 CX Cards and audio feeds.


This allows duel channel video formats such as Betacam to be captured, or Video FM + HiFi FM + Linear for many other formats like VHS or Betamax.

External crystal timing via 2 additional PCB boards, a Jig with an SMA and mainboard has allowed for under 50USD multi card sync, using 2 or more CX Cards alongside an extra input for synchronized Linear/Reference audio capture also has a extra input for head switching timing signals.

- [Raspberry Pi Pico](https://s.click.aliexpress.com/e/_DDZsAcj) as the interface and control board.
- [Adafruit Si5351A](https://s.click.aliexpress.com/e/_DFP2LoB) for generating the shared clock source with 5 potential inputs.
- [PCM1802 PCB](https://s.click.aliexpress.com/e/_DnDNSCj) ADC for L/R input baseband Linear or HiFi audio capture.


<img src="assets/cxadc-clockgen-mod/Clockgen_Complete_Gen_2_Sony_ILCE-7RM3_2025.01.18_22.44.29.jpg" width="500" height="">

Audio inputs and head switch input is on a dedicated bracket you can 3D print or drill a metal one this example is from the [kofi store](https://ko-fi.com/s/fda0b0569f).

<img src="assets/cxadc-clockgen-mod/Clockgen_Card_Back_Sony_ILCE-6000_2024.12.01_02.25.52.jpg" width="500" height="">

<img src="assets/images/Hardware/Clockgen_CX_Card_Heatsync_Sony_ILCE-6000_2024.12.01_02.24.45.jpg" width="400" height="">

Clock Speed rate (20/28.6/40/50 MHz modes) is controlled by alsamixer like an normal audio device would be, allowing to set each card to a range of fixed rates. (40MHz being standard, 28.6MHz being stock)

<img src="assets/images/Hardware/device-cxclock-alsamixer-debugmute.png" width="600" height="">

<img src="assets/images/Hardware/device-cxclock-alsamixer.png" width="600" height="">


# LaserDisc Users Mods


For Laserdisc capture you may want to use the LPF mod (low pass filter) and more information can be read in greater details on Tony's wiki that covers mods and amplifier modding to optimize for LaserDisc only use. 

- [Tony's CX Hardware mod wiki](https://github.com/tandersn/cxadc-hw-mod/wiki)


# Crystal Mod - (5-25USD)


> [!CAUTION]  
> Now considered legacy due to the clockgen mod providing a more flexible workflow, for all but LaserDisc, Video8/Hi8 tapes which are all "HiFi" only being true single RF channel capture formats.

[Generic 40MHz Fundamental](https://s.click.aliexpress.com/e/_DCCvw4L)

`ABRACON ABLS2-40.000MHz-D4YF-T` [Digikey](https://www.digikey.co.uk/en/products/detail/abracon-llc/ABLS2-40-000MHz-D4YF-T/2001514) / [Farnell](https://uk.farnell.com/abracon/abls2-40-000MHz-d4yf-t/crystal-40MHz-18pf-smd/dp/1885232) (can be sourced from most vendors)

Features:

- Increased Sampling Speed
- Increased Signal to Noise

> [!NOTE]  
> CX Cards can go up-to 57MHz on some cards, with 48MHz being possible on most white card variants with 40MHz being the standard choice as it's the most optimal SNR (Signal to Noise) wise for the ADC. 


<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-Crystal-Sony-ILCE-7RM3-2023.05.13-13.23.26.jpg"  width="500" height="">


This simple "cheep and dirty" modification is just replacing the stock crystal with a soldering iron, an instant drop-in upgrade to `40msps 8-bit capture` or `20msps 16-bit capture`, though the CX2388x-xx cards are made for upto 54MHz crystal support in testing 40MHz is generally achievable by any card, this also improves the SNR of the CX Chips and matches the target base rate of the decode projects.

This mod makes the cards ideal for Video8/Hi8/SVHS/ED-Beta/SMPTE 1" & LaserDisc capture on a budget.


> [!CAUTION]  
>  Adding a 40mm heat sync & an direct fan or pointed at fan for extra airflow is also recommended more data = more heat = shorter hardware life and possible loss of capture data.

> [!NOTE]  
> Not all crystals are perfect and some can be defective and dramatically out of spec, so It's recommended to order a few. 


# Page End


- [CXADC Readme](https://github.com/happycube/cxadc-linux3/)
- [CXADC Wiki](https://github.com/happycube/cxadc-linux3/wiki/)