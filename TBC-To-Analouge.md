The TBC format is a lossless digital version of S-Video & Composite.

These files can be played via software ld-analyse.

However hardware adapter playback has been achived, currently this is not perfect but working.

## Playing Back to Analogue Via FL2K 

Today there is one current method to take that digital file to a composite RF signal using the cheep [FL2000 based adapters](https://osmocom.org/projects/osmo-fl2k/wiki/Osmo-fl2k)

Currently, the only method of doing this is via fl2000 (fl2k) usb3.0 chips which can easily be used in software like GNU radio to output over the RED signal pin allowing pretty much plug and play with breakout adapters.

FL2K - [Aliexpress Global](https://aliexpress.com/item/4000700389933.html?) & [Reichelt Europe](https://www.reichelt.com/de/fr/adaptateur-usb-3-0-vers-vga-logilink--logilink-ua0231-p163843.html)

USB To VGA Adapter Amazon Links [UK](https://www.amazon.co.uk/BENFEI-Adapter-1080P-Female-Converter/dp/B085KX97QG/) / [USA](https://www.amazon.com/BENFEI-USB-Adapter-Male-Female/dp/B085KX97QG/)

VGA to RCA Breakout Amazon Links [UK](https://www.amazon.co.uk/Ex-Pro%C2%AE-Gold-Phono-Component-Cable/dp/B008AX8U60) / [USA](https://www.amazon.com/Digital-Analog-Adapter-Display-Converter/dp/B082RB74K4/)

FL2K Docs:

https://gitlab.hamburg.ccc.de/MarBle/fl2k-liberation

https://osmocom.org/projects/osmo-fl2k/wiki#USB-30-to-HDMI-Dongles

## 9954tony#2102 - GNU Radio Method (Linux & Windows)

Example Video's [PAL](https://www.youtube.com/watch?v=MPpJ179-ZC4) / [NTSC](https://www.youtube.com/watch?v=4cjxmLpXbyE)

[GNU Script & Instructions](https://github.com/tandersn/GNRC-Flowgraphs/tree/main/tbc_via_fl2k)

## vrunk11#1371 - TBC player (FL2K to S-Video/Composite)

Currently a work in proggress, later to be a drag and drop easy to work with player on Windows/Linux.

Currently this is only a command-line tool. 

[Offical Github Fork](https://github.com/vrunk11/fl2k_2)
