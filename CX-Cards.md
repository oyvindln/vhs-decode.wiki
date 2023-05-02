# What is a CX Card?

Conexant CX2388x-xx is an 2002 era PCI-based chip, today found with a PCIe bridge chip (Asmedia or ITE) in the 1x PCIe desktop card form factor.

![CX White](https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-Frount-High-Res-Scaled-2022.12.21.png)

CX White (CX23883-39) S-Video/RCA input.

# CXADC Driver & CX Card Wiki

This page has overview information for in-depth information on the driver and cards click the links below.

[Driver](https://github.com/happycube/cxadc-linux3/) - Installation/Usage Readme

[Wiki](https://github.com/happycube/cxadc-linux3/wiki/) - General Information and hardware information

# Why PCIe 1x Cards and not any old PCI card?

Standardised PCB layout and predictable and dependably similar performance, allowing for easy modification and standardised guides and sample caparisons.

# Ware do I buy a CX Card?

Recommended card type: [White CX23883-39](https://github.com/happycube/cxadc-linux3/wiki/Types-Of-CX2388x-Cards#cx-white-card-rca-s-video) 

AliExpress is currently the best supplier of the [CX White Card](https://www.aliexpress.com/item/1005003461248897.html) at 20~30 USD.

## Should I buy more than one card?

If you wish to do HiFi capture, capture off multiple VCRs or capture Betacam formats you should consider getting as many as you need, but you probably won't need more than two cards in most setups but as the CXADC driver now supports upto 256 cards you can scale as much as you need.

## External Amplification

Due to the limited abilities and additional noise from the internal digital gain amplifier on the CX chips, using an external RMS amplifier is an affordable way to negate the issue.

Analouge Devices [AD8367](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8367.pdf) / [AliExpress Link](https://www.aliexpress.com/item/32860308324.html) / [4.5v AA Battery Holder](https://www.aliexpress.com/item/4001194487990.html) / [Wiki Setup Link](https://github.com/tandersn/cxadc-hw-mod/wiki/AD8367-RMS-Setup)

# Cables & Adapters

On the white card without physical modification, it's recommended to use the **S-Video port (Luma or Y signal pin and ground) for FM RF signal capture** if you wish to not solder your own cables or modify the card in any way.

[S-Video to BNC Y/C Male](https://www.aliexpress.com/item/1005003333398231.html)

[S-Video to BNC Y/C Female](https://www.aliexpress.com/item/4000285983771.html)

[S-Video to BNC Male](https://www.aliexpress.com/item/32827376550.html)

[RCA to BNC](https://www.aliexpress.com/item/4000552892790.html)

# RCA to BNC Replacement

With 3 easy de-soldering taps, you can replace the RCA connector and or add another input with BNC which is a lot more reliable and flexible than RCA.

[AliExpress](https://www.aliexpress.com/item/32872810479.html) / [Amazon US](https://www.amazon.com/dp/B07F9WN3CJ) / [Amazon UK](https://www.amazon.co.uk/dp/B07F9WN3CJ/) / [eBay](https://www.ebay.com/itm/324731878335) / [Walmart Canada](https://www.walmart.ca/en/ip/PRD5NERLGP00LEU)
# Modification & Improvements

[Tony's CX Hardware mod wiki](https://github.com/tandersn/cxadc-hw-mod/wiki)

## 40mhz Crystal Mod - (5-25USD)

This simple modification is just replacing the stock crystal with a soldering iron, an instant drop-in upgrade to 40msps 8-bit capture or 20msps 16-bit capture, though the CX2388x-xx cards are made for upto 54mhz crystal support in testing 40mhz is generally achievable by any card and matches the DomesDayDuplicator, this also improves the SNR of the CX Chips.

**Note:** adding a 40mm heat sync & fan is also recommended more data = more heat = shorter hardware life and possible loss of data.

The Crystal: `ABRACON ABLS2-40.000MHZ-D4YF-T` [Digikey](https://www.digikey.co.uk/en/products/detail/abracon-llc/ABLS2-40-000MHZ-D4YF-T/2001514) / [Farnell](https://uk.farnell.com/abracon/abls2-40-000mhz-d4yf-t/crystal-40mhz-18pf-smd/dp/1885232) (can be sorced from most vendors)

Heat Sync & Fan [Aliexpress Link](https://www.aliexpress.com/item/32370780805.html?)