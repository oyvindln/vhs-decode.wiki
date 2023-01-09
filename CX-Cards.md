# What is a CX Card?

A PCI-based chip, today commonly used with a PCIe bridge chip (Asmedia or ITE) in the 1x card form factor.

![CX White](https://github.com/happycube/cxadc-linux3/wiki/assets/images/CX-Cards/CX-Card-White-Frount-High-Res-Scaled-2022.12.21.png)

CX White (CX23883-39) S-Video/RCA inputs.

# Why PCIe 1x Cards and not any old PCI card?

Standardised PCB layout and predictable and dependably similar performance, allowing for easy modification and standardised guides and sample caparisons.

# Ware do I buy a CX Card?

Recommended card type: [White CX23883-39](https://github.com/happycube/cxadc-linux3/wiki/Types-Of-CX2388x-Cards#cx-white-card-rca-s-video) 

AliExpress is currently the best supplier of the [CX White Card](https://www.aliexpress.com/item/1005003461248897.html) at 20-25USD 

# Driver & Wiki

[Driver](https://github.com/happycube/cxadc-linux3/) - Installation/Usage Readme

[Wiki](https://github.com/happycube/cxadc-linux3/wiki/) - General Information and hardware information

# Cables

On the white card without physical modification, it's recommended to use the S-Video port (Luma Pin) for RF signal capture if you wish to not solder your own cables or modify the card.

[S-Video to BNC Male](https://www.aliexpress.com/item/32827376550.html)

[S-Video to BNC Y/C Male](https://www.aliexpress.com/item/1005003333398231.html)

[S-Video to BNC Y/C Female](https://www.aliexpress.com/item/4000285983771.html)

[RCA to BNC](https://www.aliexpress.com/item/4000552892790.html)

# Modification & Improvements

[Tony's CX Hardware mod wiki](https://github.com/tandersn/cxadc-hw-mod/wiki)

## 40mhz Crystal Mod

This simple modification is just replacing the stock crystal with a soldering iron, an instant drop-in upgrade to 40msps 8-bit capture or 20msps 16-bit capture, although we have hit up to 54mhz in testing 40mhz is generally achievable by any card you get, 

**Note:** adding a 40mm fan and or heat sync is also recommended more data = more heat = shorter hardware life. 

Crystal ABRACON ABLS2-40.000MHZ-D4YF-T [Digikey](https://www.digikey.co.uk/en/products/detail/abracon-llc/ABLS2-40-000MHZ-D4YF-T/2001514) / [Farnell](https://uk.farnell.com/abracon/abls2-40-000mhz-d4yf-t/crystal-40mhz-18pf-smd/dp/1885232) (can be sorced from most vendors)

## External Amplification

Due to the limited abilities and additional noise from the internal digital gain amplifier on the CX chips, using an external RMS amplifier is an affordable way to negate the issue.

Analouge Devices [AD8367](https://www.analog.com/media/en/technical-documentation/data-sheets/AD8367.pdf) [AliExpress Link](https://www.aliexpress.com/item/32860308324.html) / [4.5v AA Battery Holder](https://www.aliexpress.com/item/4001194487990.html) / [Wiki Setup Link](https://github.com/tandersn/cxadc-hw-mod/wiki/AD8367-RMS-Setup)
