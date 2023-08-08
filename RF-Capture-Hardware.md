# RF Capture Hardware


This is a sub-doc about ADC's & SDRs that can be used for the decode projects this list includes standardised and currently being worked on methods.


# What are we looking for?


1khz to 40mhz range SDRS so 20msps+ effective sampling units, lesser units are also handy for testing and HiFi however.


# Standardised 


## CX Card


28.6msps 8-bit / 40msps 8-bit / 54msps 8-bit

DomesDayDuplicator (DdD)

40msps 10-bit 

RTLSDR


# Non-Standardised 


## RX888 MKII / RX-888 MKII 

[Info](https://www.sdr-radio.com/rx-666) / [AliExpress (Global/MSRP)](https://www.aliexpress.com/item/1005003963199464.html) / [Amazon UK](https://www.amazon.co.uk/Jeanoko-Software-Defined-Receiver-Transceivers/dp/B09TNHTGGG) / [Amazon US](https://www.amazon.com/Software-Receiver-Aluminum-Enclosure-1kHz%E2%80%9164Mhz/dp/B09FB425CQ/)

Limited Linux Support, developing slowly, working windows support more testing and testers required.


## HackRF One 


[Original](https://greatscottgadgets.com/hackrf/one/) / [AliExpress Clone](https://www.aliexpress.com/item/1005003422032409.html?)

The original has been used by several members for testing but the clones that are under half the price.


## RSP1 / MSI-SDR / Msi2500 / Msi001


8-bit 20msps ADC

There is two main physical versions, the physical multi input and the compact DIP switch configurable ones.

[AliExpress Compact DIP Bare](https://www.aliexpress.com/item/1005004898879316.html?)

[AliExpress Compact DIP With Shell](https://www.aliexpress.com/item/1005003800470360.html)

[AliExpress Physical Breakout](https://www.aliexpress.com/item/1005005585598816.html?)

[Extensive Docs](https://github.com/EndlessEden/msiSDR/commit/b96ffa89716914aed1496883bd6110a02c6373cc)

https://revspace.nl/Msi2500SDR

https://www.jotrin.com/product/parts/MSI001

[Follow The Original Discussion On Discord](https://discord.com/channels/665557267189334046/665834485975351307/1131763326624468992)

[07.08.2023 Continued Discussion On Discord](https://discord.com/channels/665557267189334046/665834485975351307/1138198002822037504)

Notes

The msi2500 is a variable bit (8 to 14 bit) ADC and DSP with USB interface. (See: msi2500-BlockDiagram.jpg)

The result is:
a range from 10 kHz to 1 GHz (with a hole at 250-400 MHz)
a bandwidth of up to 10 MHz,

MSPS from 2 to 6 MHz  (14-bit)
MSPS from 6 to 8 MHz  (12-bit)
MSPS from 8 to 9 MHz  (10 bits)
MSPS from 9 to 10 MHz (8 bits)

With a SNR of 60 dB.