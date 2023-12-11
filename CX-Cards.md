# What is a CX Card?


Conexant CX2388x-xx is an 2002 era PCI-based chip, today found with a PCIe bridge chip (Asmedia or ITE) in the 1x PCIe desktop card form factor.

With [CXADC](https://github.com/happycube/cxadc-linux3/) it becomes an powerful 28-40msps 8-bit Analouge to Digital Converter!

![CX White](https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-Frount-High-Res-Scaled-2022.12.21.png)

CX White (CX23883-39) S-Video/RCA input.


# CXADC Driver & CX Card Wiki


This page has overview information, for more in-depth information on the driver and cards click the links below.

[Driver](https://github.com/happycube/cxadc-linux3/) - Installation/Usage Readme

[Wiki](https://github.com/happycube/cxadc-linux3/wiki/) - General Information and hardware information


# Ware do I buy a CX Card?


Recommended card type: [White CX23883-39](https://github.com/happycube/cxadc-linux3/wiki/Types-Of-CX2388x-Cards#cx-white-card-rca-s-video) 

AliExpress is currently the best supplier of the [CX White Card](https://www.aliexpress.com/item/1005005186457820.html) at 20~30 USD.

**Why PCIe 1x Cards and not any old PCI card?**

Standardised PCB layout and predictable and dependably similar performance, allowing for easy modification and standardised guides and sample comparison.


## Should I buy more than one card?

For Video8/Hi8/LaserDisc FM RF capture you will only need one card for Video/Hifi RF.

For SMPTE-C/SMPTE-B you will only need one card for Video RF but will require a syncronised solution for Audio/Timecode.

Buy 2 or more if you wish to do 

- VHS/SVHS/Betamax/SuperBeta Video + HiFi (now with syncronised timing!)
- Betacam/Betacam SP/MI/MII/W-VHS duel video channel capture.
- Have a flexiable setup or do multible decks at the same time.

Owning an [RTLSDR](RTLSDR) is ideal for calibrating HiFi or If you already have a DomesDay Duplicator is a defacto choise.

The CXADC driver now supports upto 256 cards so setups can be scaled as much as you need, and external timing sources allow it to do clock locked sampling of diffrent signals in the same deck, so zero hardware audio/video drift issues.


# Cables & Adapters


On the white card without physical modification, it's recommended to use the **S-Video port (Luma or Y signal pin and ground) for FM RF signal capture** if you wish to not solder your own cables or modify the card in any way.

- [S-Video to BNC Y/C Male](https://www.aliexpress.com/item/1005003333398231.html)
- [S-Video to BNC Y/C Female](https://www.aliexpress.com/item/4000285983771.html)
- [S-Video to BNC Male](https://www.aliexpress.com/item/32827376550.html)
- [RCA to BNC](https://www.aliexpress.com/item/4000552892790.html)


# How to Improve CX Cards


## YouTube Modification Video


[![CX-Card-Modification-Guide](https://img.youtube.com/vi/O8pYwFwY9VY/0.jpg)](https://www.youtube.com/watch?v=O8pYwFwY9VY)


## External Amplification


Due to the limited abilities and additional noise from the internal digital gain amplifier on the CX chips, using an external RMS amplifier is an affordable way to negate the issue, and is a soft mod to the capture chain in most setups for tape formats.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware/Analog-Devices-ADV8367-RMS-Sony-ILCE-6000-2023.03.08-21.19.49.JPG" width="400" height="">

The go to today is the Analog Devices [AD8367](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8367.pdf) / [Pot-less AliExpress Link](https://www.aliexpress.com/item/32860308324.html) / [With Pot AliExpress Link](https://www.aliexpress.com/item/1005003457407163.html?) / [4.5v AA Battery Holder](https://www.aliexpress.com/item/4001194487990.html) / [Wiki Setup Link](https://github.com/tandersn/cxadc-hw-mod/wiki/AD8367-RMS-Setup)


## Cooling Mod 


<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-Card-Heatsync-Fan-Mod-Sony-ILCE-7RM3-2023.05.14-01.29.09.jpg"  width="400" height="">

Adding a 40mm heat sync & fan is also recommended. Faster sampling = data output = more heat = shorter hardware life and possible loss of data due to overheating.

File the standard mounts down as not to touch board compoents and glue heatsync/fan unit onto chip, Do NOT forget to use thermal paste and or a pad on the heatsync.

Silicone is recommended over hot glue due to risk of melting, and ease of removal without damaging parts.

Requirements: 

- [Soldering Iron, Bevel/Conical Tip, Flux, 60/40 Solder](Hardware-Installation-Guide#helpful-videos-for-absolute-beginners)
- [40mm heat sync & fan](https://www.aliexpress.com/item/32370780805.html?) 
- [Thermal Pad](https://www.aliexpress.com/item/33040781767.html?) / [Thermal Paste](https://www.aliexpress.com/item/1005004187630054.html?)
- [Silicone Glue](https://www.aliexpress.com/item/4000959632758.html?)


## C31 Removal 


<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-C31-Removed-Sony-ILCE-7RM3-2023.05.13-13.23.54.jpg"  width="400" height="">


Note lable on the white card picture above these cards have a bridging capasitor on pad C31 this bridges the 2 input pads for RCA/BNC connectors, and causes worse captures, its best to remove with a iron tap both sides then lightly pressure from one side to kock it off the 2 pads its soldered to, or remove with a gental twist with tweezers/plyers.


## RCA to BNC Replacement


<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-BNC-Mod-Sony-ILCE-7RM3-2023.05.13-13.47.03.jpg"  width="400" height="">


With 3 de-soldering taps and a pair of flush cutters, you can replace the RCA connector and or add another input with BNC which is a lot more reliable and flexible than RCA.

[AliExpress](https://www.aliexpress.com/item/32872810479.html) / [Amazon US](https://www.amazon.com/dp/B07F9WN3CJ) / [Amazon UK](https://www.amazon.co.uk/dp/B07F9WN3CJ/) / [eBay](https://www.ebay.com/itm/324731878335) / [Walmart Canada](https://www.walmart.ca/en/ip/PRD5NERLGP00LEU)


## 40mhz Crystal Mod - (5-25USD)

-  Sampling Speed

<img src="https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-White-Crystal-Sony-ILCE-7RM3-2023.05.13-13.23.26.jpg"  width="500" height="">


This simple "cheep and dirty" modification is just replacing the stock crystal with a soldering iron, an instant drop-in upgrade to `40msps 8-bit capture` or `20msps 16-bit capture`, though the CX2388x-xx cards are made for upto 54mhz crystal support in testing 40mhz is generally achievable by any card and matches the DomesDayDuplicator, this also improves the SNR of the CX Chips, this mod makes the cards ideal for SVHS/ED-Beta/SMPTE 1" Type-C & LaserDisc capture on a budget.

The Crystal: [Generic 40mhz Fundamental](https://www.aliexpress.com/item/1005004606214571.html?) or `ABRACON ABLS2-40.000MHZ-D4YF-T` [Digikey](https://www.digikey.co.uk/en/products/detail/abracon-llc/ABLS2-40-000MHZ-D4YF-T/2001514) / [Farnell](https://uk.farnell.com/abracon/abls2-40-000mhz-d4yf-t/crystal-40mhz-18pf-smd/dp/1885232) (can be sorced from most vendors)

**Note:** adding a 40mm heat sync & fan is also recommended more data = more heat = shorter hardware life and possible loss of data.


# External Clock Mod 

- Software Defined Crystal Rate
- Hardware Syncroniced Muli-Card Capture
- Hardware Synchronised Linear/Baseband Audio Capture

The most advanced mod avalible today, using an external cystal timing source we can have drift free capture with 2-4 CX Cards and audio feeds.

This allows duel channel video formats such as Betacam to be captured, or Video FM + HiFi FM + Linear for many outher formats like VHS or Betamax.

Possible thanks to [cxadc-clock-generator-audio-adc](https://gitlab.com/wolfre/cxadc-clock-generator-audio-adc) By Rene Wolf

External crystal timing via 2 additional PCB boards, a Jig with an SMA and Mainboard has allowed for under 50USD multi card sync, using 2 or more CX Cards alongside a extra input for synbcroised Linear/Refrance audio capture also has a extra input for headswiching timing signals.


- [Raspberry Pi Pico](https://www.raspberrypi.com/products/raspberry-pi-pico/) as the interface and control board.

- [Adafruit Si5351A](https://www.adafruit.com/product/2045) for genarating the shared clock source with 5 potential inputs.

- [PCM1802](https://www.ti.com/product/PCM1802) ADC for L/R input Linear/HiFi audio capture.

<img src="assets/images/Hardware/External-Clock-CX-Card/cxadc-clock-generator-audio-adc-mainboard-assembled-fully-sma-marked.jpg" width="400" height="">
<img src="assets/images/Hardware/External-Clock-CX-Card/CX-White-Card-Jig-Horisontal-SMA-Jitterbug.jpg" width="442" height="">

<img src="assets/images/Hardware/External-Clock-CX-Card/CX-White-Card-Heatsync-Jig-Horisontal-SMA-Jitterbug.jpg" width="442" height="">

Audio Inputs and Headswitch Input is on a dedicated bracket you can 3D print.

<img src="assets/images/Hardware/External-Clock-CX-Card/cxadc-clock-generator-audio-adc-pc-connections.png" width="400" height="">


Clock Speed & Audio is controlled by a CLI application.

<img src="assets/images/Hardware/device-cxclock-alsamixer-debugmute.png" width="600" height="">

<img src="assets/images/Hardware/device-cxclock-alsamixer.png" width="600" height="">


# LaserDisc Capture

For laserdisc you may want to use the LPF mod (low pass filter) and more information can be read in greater details here:

[Tony's CX Hardware mod wiki](https://github.com/tandersn/cxadc-hw-mod/wiki)