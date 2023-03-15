December 2021 Notebook Established

# Panasonic NV-HS950B (K-Deck) & VW-EC300E Control Deck

VCR Cost: 190GBP UK Mainland 06 Oct 2021
Deck Cost: 10GBP UK Mainland 13 Nov 2021

This VCR was acquired with the full intent to modify and use as a premium testbed for PAL family archive import.

# Panasonic DMR-ES10 Recorder (TBC Passthrough)

Cost 25GBP 27 Jul 2021

Acquired for reference use DMR-ES15 is still needed and it was noted other player/recorders have the TBC like ability's.

# JVC GR-AX280E - Grandfathers Camcorder

Killing the originals IC chip I got another off eBay as this is required as a reference item due to that being 99% of family VHS medias source

# JVC SVHS-C GR-SXM740u Camcorder

11 Jul 2021
Currency Used: GBP to USD
Item:    $82.49
Postage: $17.29
Import:  $25.04
Total:   $124.82

Imported form the USA to generate native NTSC signals and to play with camcorder's built in TBC.

# Panasonic MD850 (2x)

# Panasonic AG5620

add data


flac --best --sample-rate=20000 --sign=unsigned --channels=1 --endian=little --bps=8 --blocksize=65535 --lax -f INPUT.u8 -o OUTPUT.flac

I think I found the issue with the ddd captures and hifi-decode.
Unsigned 16 bit raw format is not supported yet.
[20:22]
sox -r 40000 -e unsigned-integer -b 16 -c 1 DdD-Turkish_Tape-HiFi-RF_2022-09-08_01-41-24.raw -e signed-integer -b 16 -c 1 -r 40000 DdD-Turkish_Tape-HiFi-RF_2022-09-08_01-41-24.s16
[20:24]
Also, something wrong with the sample rate, seems to decode better with --cxadc flag
[20:28]
Right channel seems to decode but the left one is noise.
