# Media Archival Guide


There is a deep confusion between archives and copies of media this guide goes over what an archive is and the process of making archives which has three stages.

- Physical Handling, this includes cleaning, baking and packing tapes before capture if needed.

- Digital Archival, this includes storage and indexing of captured and decoded data.

- Physical Archival, this includes storage and indexing of physical media tapes, data discs, data tapes.


# What is an archive?


An archive is two key things, long-term and unchanging record of media, from art to text and now video and audio data too.

In historical context an compiled collection of information duplicated over and over or sealed in a airtight toom or vessel.

Best common historical example of this practice is religious scriptures the youth would make a exact copy so each generation would have a copy.


# Workflow 
 

This guide is agnostic for both digital and analogue tape formats, and even covers standard digital data and production workflows the main difference is digital formats take less initial ingest effort.

The scope of this guide is intended to cover the archival of

RF Data, Logging Data, Decoded Data, Audio/Visual Data

Tapes, LTO Tapes, Optical Archives

Storage Mediums, there is a few options but it all boils down to HDD short term, LTO long term Optical very long term in real world terms, there is emerging quartz/liquid/biological tech but like with all storage systems redundancy is as critical as well actually being able to obtain and maintain, HDD has the highest maintained cost with fixed life of a decade +- while LTO tape is 20~35 year cold store format that requires a controlled storage condition, ware as optical keep it in a cool dry place and it will last as long as the plastics remain stable so 100s of years if you got a good mould.

HDD goes upto 22TB per 3.5inch drive, SSD goes upto 100TB per 3.5inch drive, LTO goes upto 17.4TB per tape


# Digital File Systems & Formats

Today there is two long term file system formats, alongside exFat, NTFS, ext4 used for recording media, windows, and Linux respectively.

## UDF - Universal Disc Format


This format is used by all optical media in the digital era starting in 1995 this allows for universal reading support by practically any past or current operating system or interface such as desktops to phones if you can find a reader or sample the pits you can extract the data off discs. 

## LTFS - Linear Tape File System

This file system is meant to be universal standard for Linear Open Tape starting from generation 5 released in 2010 allowing for a easy and universal format between desktop station and autoloader mounted archives.

However support is mostly orientated around MacOS/Windows Linux is iffy.

# The Optical Archive


What do I "just buy" to get started? is a common question it boils down to workflow and cost.

If money is no object then build a NAS, and clone/backup everything twice and burn 2 optical sets in two physically different locations. 


Blu-Ray BDXL Reader/Writer recommendation wise falls on [Asus BW-16D1HT](https://www.asus.com/uk/motherboards-components/optical-drives/internal-blu-ray-drive/bw16d1ht/) 60~100USD (Global Price) for dedicated stations this is the end in terms of covering the CD/DVD/BD specs as they currently stand and has been firmware unlocked by the community [Firmware Unlocking Tools](https://drive.google.com/file/d/1DPhvUK8FwGMxg65oOtrPyoMc_bj0284J/) allowing for UHD ripping support and full control over burning speed modes.

If making a fixed archive I would recommend buying 

For a fixed archive having 2-3 units and vacuum packing 1~2 readers with your archive media is recommended this can be alongside an basic computing system with an optical archival disc and a flash based memory storage, there is many ways to go about it but bare in mind simple and redundant is the key, but being able to migrate to other systems is essential.

Note Blu-Ray (BD) units can do 25/50GB discs but BDXL can do 100/128GB discs.

You can flash the firmware with one that allows UHD ripping and full manual overrides such as speed control.

Unlike Laserdisc's today proper air/water tight moulding and forever adhesives with inert materials are common have been for a decade now.

Laser technology of the level required to read media is considered primitive and at the consumer level anyone could make a reader.


## One simple reason is the cost of Bit-Rot


SSDs have limited life without power all flash memory degrades this can be 1 year or 25 years.

HDDs need mechanical replacements and are not immune from magnetic radiation and thermal shifts, bit rot, bit flips, cosmic rays etc and have 6-10 year rated life.

Optical just needs a crush proof box, and a 405nm laser to read it in 100+ years which is today mass fabricated for many uses once written and verified its a solid medium.


## What are archival grade optical discs?


Optical Discs are 2 things polycarbonate and some form of manipulatable material to store pits of information.

In simple terms, its just an in-organic substrate with proper moulding around the writable material.

This means no contaminate from air to water etc gets in so nothing can damage it just sitting in a box thermally cycling or in the event of floods etc polycarbonate is natural to most chemicals. 


# Optical Disc Options

- M-Disc
- DM Archive
- Standard BDXL (DataLifePlus or better grade)
- Glass Master Discs (Extreme Cost)

## Basics of Blu-Ray Disc Sizes  

BD   is 1-2 layer discs only.

BDXL is 3-4 layer discs only.

Sony BDXL 128GB is the largest consumer format disc you can buy.

---------

- SL - Single Layer 
- DL - Duel Layer
- TL - Triple Layer
- QL - Quad Layer

---------

| Format     | Sides   | Layers | Size GB | Size GiB | M-Disc | DM Archive | GlassMasterDisc |
|------------|---------|--------|---------|----------|--------|------------|-----------------|
| DVD-R      | Single  | 1      | 4.7GB   | 4.37GiB  | Yes    | No         | No              |
| DVD-R-DL   | Single  | 2      | 7.5GB   | 7.96GiB  | No     | No         | No              |
| BD-R       | Single  | 1      | 25GB    | 23.3GiB  | Yes    | Yes        | Yes             |
| BD-R-DL    | Single  | 2      | 50GB    | 46.6GiB  | Yes    | N/A        | Yes             |
| BDXL-TL    | Single  | 3      | 66GB    | 61.4GiB  | No     | N/A        | No              |
| BDXL-TL    | Single  | 3      | 100GB   | 93.1GiB  | Yes    | N/A        | No              |
| BDXL-QL    | Single  | 4      | 128GB   | 119.2GiB | No     | N/A        | No              |

| Format       | Sides   | Layers | Size GB | Size GiB  | Sony ODA Cartridge |
|--------------|---------|--------|---------|-----------|--------------------|
| Archive Disc | Duel    | 8      | 500GB   | 465.66GiB | 5.5TB - 12 Discs   |


- DVD-R Single layer 4.7GB (4.37GiB)

- DVD-R Duel layer 8.5GB (7.96GiB)

- BD-R Single layer 25GB (23.3GiB)

- BD-R-DL Dual layer 50GB (46.6GiB)

- BDXL-TL Triple layer 66GB (61.4GiB) (Release & game media - non off-shelf)

- BDXL-TL Triple layer 100GB (93.1GiB)

- BDXL-QL Quad Layer 128GB (119.2GiB)


---------

## M-Disk


Millennial Disc made by Millenniata (Fabricated and sold by Verbatim/Ritek today)

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/M-disc-comparison-blank-vs-written.jpg"  width="300" height="">

M-Discs have a black/grey look when burned, shiny golden look when non-burned.

(Note: sliver looking discs are not genuine M-Discs)

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/Blu-Ray-&-BDXL-Sony-ILCE-6000-2023.04.02-19.22.16.jpg"  width="400" height="">

M-Disc Logo on the current generation [Asus BW-16D1HT](https://www.asus.com/uk/motherboards-components/optical-drives/internal-blu-ray-drive/bw16d1ht/).


All Current (2016-Present) DVD, BD, and BDXL burners support their respective M-Disk versions.

M-Disk only has 4 standard certified format versions.

* DVD-R Single layer 4.7GB (4.37GiB)

* BD-R Single layer 25GB (23.3GiB)

* BD-R-DL Dual layer 50GB (46.6GiB)

* BDXL-TL Triple layer 100GB (93.1GiB)


What makes the M-Disc different, is its of the first ISO/IEC 10995 rated archival formats, using non-organic glassy carbon material, that's neutral to temperature shifts and radiation, instead of dyes and metals used on other media, its only weak point is the polycarbonate plastics which have a 1000+- year life the carbon holding the data could last longer, unlike normal discs M-Discs have a high standard of validation for there plastics moulding and have perfectly smooth edges so no air/moisture can get into the disc layers.

In use it's exactly like a normal DVD/BD/BD-DL/BDXL-TL in terms of read/write process with a bit of data saying "hey use higher power mode to burn" and are slightly slower to burn than standard disks using only the 2x speed.

The cost is reasonable to adopt with modern units like the [Asus BW-16D1HT](https://www.asus.com/uk/motherboards-components/optical-drives/internal-blu-ray-drive/bw16d1ht/) as its a 3 in one, DVD/BD/UHD-BD ripping, standard disc burning, and M-Disc burning.

So the cost of adoption is 50GBP / 70USD for top-end BDXL reader/writers M-Disk wins in terms of future-proofing and cost of interface hardware with UDF disk formatting supported on all computer platforms from desktops and even IOS/Android based smartphones.


## DM Archive 


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/DM-Archive-Disc-Reader.png"  width="300" height="">


[Pioneer DM Archive](https://web.archive.org/web/20230303071045/https://www.cdrinfo.com/d7/content/pioneer-japan-releases-new-bdr-wx01dm-external-bddvdcd-writer-jis-x6257-standard-and-100) - Basically Japan Gov backed M-Disc

JIIMA Standard / JIS X6257 / ISO/IEC 16963

This is the newest system standardised by Japan for Blu-Ray based discs using the "DM Archive" or defect management, similar to M-Disc with high standard of disc fabrication but with an extra layer being "certified" players with long life builds and low mechanical failure potential.

[BDR-WX01DM](https://www.amazon.co.jp/-/en/gp/product/B0BS6F1TRV/ref=ox_sc_act_title_1?smid=AN1VRQENFRJN5&psc=1) - BDXL Player/Reader/Burner

[Pioneer IPS-BD11J03P](https://www.amazon.co.jp/-/en/gp/product/B0BSB7WNRS/) BD-R 25GB - Certified Discs (3 Pack)

Limited to 25GB Discs possible to see upto 128GB in the future.

These solutions are at the 30~100TB of data point in terms of raw practical cost effectiveness.

## [Sony Optical Archive & PetaSite](https://pro.sony/en_GB/products/optical-disc) 

* Discontinued support as of May 2023, (Will update if changes occur as this was quite popular as a one time migration workflow from LTO)

Sony has there own in-house version of M-Disk starting from 2006 with XDCAM discs to today with there Archive Disc, a translucent high-density duel sided write once disc.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/sony-ods-d380u_front.png"  width="300" height="">

Using a platter of 12 (500GB) duel sided disks in a cartridge at 200USD per 5.5TB 

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/Sony-ODC-Optical-Disc-Cartrige-Open.png"  width="300" height="">

A very cost-effective solution for large archives i.e 100+ 3-6 hour tapes, but at a cost of 4000-5000USD for the desktop reader/writer units these have a high entry adoption cost, the software suite is free and self-contained for Linux/MacOS/Windows but not open source however, disks do use the UDF (Universal Disk Format) system so can be read easily later on rated for a 50-100+ year shelf life.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/ODA_Petasite_Library_Components.png"  width="300" height="">

Rackmount scale in 7U units [PetaSite](https://pro.sony/en_GB/products/optical-disc/petasite-solutions) system with automated loading and unloading of cartridges providing a full-scale optical version of LTO, meant primarily for permanent offline or recovery backup storage as they can't be overwritten by software and require mechanical destruction to be erased, water chemical and electronic interference cant damage this format in most real-world disaster situations.

| Product	| Capacity (GB)	| Write Type | Generation |
|-----------|---------------|------------|------------|
| ODC300R	| 300	        | Write-Once | 1          |
| ODC300RE	| 300	        | Rewritable | 1          |
| ODC600R	| 600	        | Write-Once | 1          |
| ODC600RE	| 600	        | Rewritable | 1          |
| ODC1200RE	| 1200	        | Rewritable | 2          |
| ODC1500R	| 1500          | Write-Once | 2          |
| ODC3300R	| 3300	        | Write-Once | 2          |
| ODC5500R	| 5500	        | Write-Once | 3          |

The Interface is `SAS`, or `Fiber Channel`, however desktop units are `USB 3.0 Type-B`, `USB 3.2 (20Gbps) Type-C` or `Fiber` & `MiniSAS` with 19.5V power.


## LTO Linear Tape-Open


<img src="assets/images/archival-hardware/SpectraStack-Top-OFF-LF-Angle-2MB.png" width="300" height="">

IBM's 20-year tried and true digital tape archival medium adopted by everyone.

LTO is a linear tape based data system, while the move away from tape in the consumer to broadcast world has been fluid for initial capture and ingest alongside masters, LTO tape remains a industry standard for backup and physical site to site data migration of large projects or library's, and long-term archival across the small the large scale business and consumers with high data loads.

This scales from desktop/external desktop to rackmount scale units 1U to 4U to 42U with automated loading systems, meant primarily for long-term offline or on-site backup recovery storage.

LTO 1~4 has now been phased out of common use, with LTO5-6 being widely available to consumers from the ex-business and enterprise users

Newer tape drives are still 1000-3000USD or more however LTO 5-6 readers can be had for 100-500USD on average via the used market in working conditions, LTO readers however have a limited head life and do require cleaning like any tape based system.

----------

Example of a modern external unit from [UNITEX](https://www.unitex.co.jp/en/products/hardware/lto/lto-tapedrive/) (4-7k USD with LTO7-9 readers)

<img src="assets/images/archival-hardware/UNITEX-LTO-External-2022-product11-34.png"  width="300" height="">

While external USB 3.0 and Thunderblot 3 units may seem expensive you can make your own for around 300USD using existing off shelf adapters, and using generic SAS cards available on the used market for 15-50USD.

[USB 3.0 to SAS](https://www.amazon.co.uk/Adapter-Reader-Enclosure-Docking-Station-SAS/dp/B09HXKYHRG?) - These docs might support LTO though these have not been tested.

[Thunderblot 3 to PCIe 16x](https://www.aliexpress.com/item/1005001386115401.html) / [Intel Dev Board Thunderbolt 3 to PCIe 8x](https://www.amazon.in/Type-C-Express-M-Key-Convert-Cable/dp/B06XSBGDN4)


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/LTO-Tape-Insides.jpg"  width="300" height="">

The drives use the `SAS` interfaces natively or housed for `Fiber Channel` or `FC` use however bay type units are adapted for desktop use, with housing that provides a power supply and internal fan offering, `USB 3.0`, `ThunderBlot 3` and `MiniSAS` interfaces in either single or multi port offerings.

(Note: express card to SAS adapters also exist.)

(Note: some older LTO 1~4 hardware has `SCSI` interfaces only on there drive units, then the modern `SAS`)

The Types are `External Desktop`, `Single 5.25" Bay Half Height`, `Duel 5.25" Bay Full Height`, `Fiber Channel Autoloader` & `Duel 5.25" Bay Full Height Mounted inside a Fiber Autoloader`

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/archival-hardware/Types-of-LTO-reader-writer-units.png"  width="300" height="">



(Image credit Ben Cartwright Cox [Live](https://blog.benjojo.co.uk/post/lto-tape-backups-for-linux-nerds) / [Archive](https://web.archive.org/web/20220127113637/https://blog.benjojo.co.uk/post/lto-tape-backups-for-linux-nerds))

Tapes are barcoded for indexing with there own ID names on each tape, but also small memory modules. 


| Media ID | Cartridge Type | Native Capacity      | Compressed Capacity  | LTFS Capacity     |  Year Introduced | Backwards Support | Transfer Rate |
|----------|----------------|----------------------|----------------------|-------------------|------------------|-------------------|---------------|
| L1	   | LTO-1	        | 100GB  (93.1323 GiB) | 200GB  (186.264 GiB) | Not Compatible    | 2000             | None              | 20MB/s        |
| L2	   | LTO-2	        | 200GB  (186.265 GiB) | 400GB  (372.529 GiB) | Not Compatible    | 2003             | LTO-1             | 40MB/s        |
| L3	   | LTO-3	        | 400GB  (372.53 GiB)  | 800GB  (745.06 GiB)  | Not Compatible    | 2005             | LTO-2             | 80MB/s        |
| L4	   | LTO-4	        | 800GB  (745.06 GiB)  | 1.6TB  (1.49 TiB)    | Not Compatible    | 2007             | LTO-3, LTO-2      | 120MB/s       |
| L5	   | LTO-5	        | 1.5TB  (1.36 TiB)    | 3TB    (2.73 TiB)    | 1.25TB (1.13 TiB) | 2010             | LTO-4, LTO-3      | 140MB/s       |
| L6	   | LTO-6	        | 2.5TB  (2.27 TiB)	   | 6.25TB (5.68 TiB)    | 2.3TB  (2.09 TiB) | 2012             | LTO-5, LTO-4      | 160MB/s       |
| L7	   | LTO-7	        | 6TB    (5.45 TiB)    | 15TB   (13.32 TiB)   | 5.6TB  (5.09 TiB) | 2015             | LTO-6, LTO-5      | 300MB/s       |
| L8       | LTO-8          | 12TB   (10.91 TiB)   | 30TB   (27.93 TiB)   | 11.3TB (10.2 TiB) | 2017             | LTO-7             | 360MB/s       |
| L9       | LTO-9          | 18TB   (16.37 TiB)   | 45TB   (40.92 TiB)   | 17.4TB (15.8 TiB) | 2021             | LTO-8             | 400MB/s       |



LTO tapes use high partial density magnetic tape, with current data storage encoding methods and physical manufacturing methods, sadly these are still very susceptible to high electromagnetic radiation but more so heat and moisture alongside mechanical ware and like videotape, these won't last long in high temperatures or survive floods but they are good for 20-35 years of shelf life in stable climates but have a high media migration cost to consumers.

The benefits is clear however, kinetic stability you can pack these in a fight case and air-drop them the tape wont move there is no micro gearing, platters or lubricants to be damaged like an hard drive.

There is a great blog about the tape format and how to use the more affordable yet less accessible "FC" Fibre Channel based loaders.


## Checksums & Verifying Archives


Physical print sheets should always be stored with archives internally and or externally.

The point of checksums today is to verify a clean file upload or download and backups are still clean, this is both a data corruption/manipulation detection system but an foundation for offline or archival storage systems, if you cant verify something is wrong early it could be too late to recover.

Key value in doing this is confirming data moved from HDD/SSD system to system and or burned to M-Disks for example is an exact copy without system or user errors in the process.

[RapidCRC](https://ov2.eu/programs/rapidcrc-unicode) / [TeraCopy](https://www.codesector.com/teracopy) - Windows GUI Tools

[GTKHash](https://github.com/tristanheaven/gtkhash) - Linux GUI Tool

How this works is it computes a unique hash value for every single byte of data this sring of values and looks like the following:

CRC: 

`2E462BD1`

MD5: 

`5f57918b7e888db9b231169003faa2b3`

SHA3-512:

`9C6269C2D26B37B6086CDFC443FA31B20FF9BF5D68A12299FB3E9A275FA36DC8D6CFD32ABCBBFD43C64DEA5947F8BD7E70C84420CDCA85AEEA56654B0202097C`

-------

CRC/CRC32 is used internally by NTFS and most applications for data transit like Google Drive.

MD5 is small enough to embed into most file names and is standard for most checksum use, with databases and torrents for example.

Sha3-512 is current archival standard for large datasets ware 1 bit of error cant go unnoticed.

An combination of CRC/MD5 & Sha3-512 is recommended for data integrity validation although it should be noted CRC32 can be embedded into files stored on NTFS systems like what windows uses.

Although FLAC/RAW files have an degree of redundancy and the time base corrected files are header-less so a few bit flips wont destroy captures easily this process is more about ensuring the `.json` & supporting files remain in tact.

FFV1 has checksums on the frame level for example. 


## Packing Tapes 

<img src="assets/images/meterials-handling-guide/Betamax-VAC-Packed-Sony-ILCE-6000-2023.03.09-22.07.11.jpg"  width="500" height="">

The Vacuum Sealer

Suck Air Out, Melt Tight, Store Cold. 

Vacuum Sealer's are amazing generic hardware with an air pump and a hot strip element to melt the plastic, though these are also very handy for food prep/pantry storage the generic units can be found globally for 10-15USD in local markets and like wise for small to large sized bags.

[Aliexpress - Decent Unit](https://www.aliexpress.com/item/1005005113978062.html?) / [Aliexpress - Generic Unit](https://www.aliexpress.com/item/1005004984259063.html?)

Ensure the plastic bag is long enough for the given tape format. 

8 MiniDV, 1x Beta, 2x (S)VHS-C type tapes typically fit in normal bags that come with your average cheep vacuum sealer.


<img src="assets/images/meterials-handling-guide/VHS-C-VAC-Packed-Sony-ILCE-6000-2023.03.11-00.51.10.jpg"  width="400" height="">

<img src="assets/images/archival-hardware/Embossing-Vacuum-Bag-B2D-3.jpg"  width="600" height="">


## Storing Media


Light Exposure: None 

Humidity: 40% or less (Vac Packed = None) (Humidity = air water content level)

Temperature should be 10°C to 15°C (40~50°F)

If you cant vac pack your media its recommended to get de-humifying CaCl2 boxes or Silica bags.

<img src="assets/images/archival-hardware/500ml-Desiccant-Moisture-Absorber-Box.jpg"  width="300" height="">

Silica can be thermally cooked off to bake the water contents out o f them.

<img src="assets/images/archival-hardware/Silica-Gel-Desicant.jpg"  width="300" height="">

If your in a high humidity situation using a dry chamber is a good idea in some cases.

<img src="assets/images/archival-hardware/forspark-camera-dry-cabinet-dehumidifier.jpg"  width="400" height="">


Storing media inside a pelican case is a good idea for short term or in-home archival, broken deep freezers are also handy for making archival boxes as they keep most thermal radiation out alongside being airtight enough to prevent humidity rises, metal lined units also act as faraday cages to some extent.

Affordable archival is storing material below the permafrost line depth 1-6 meters this varies based on your geographic location.


## Archival Sheet Layout


Tape Name:

Tape ID: 

Tape Format:

Tape TV System:

QR Code / Digital File Name & Location: 

Checksum List:


## Useful Links

https://archive.ph/20130205161529/http://www.videointerchange.com/tape.htm


## Mobile Phone / Network Terminal Use 


You can read CD/DVD/BD/BDXL UDF formatted discs via USB OTG with many apps.

Android [DISC LINK Platinum by Hitachi-LG Data Storage](https://play.google.com/store/apps/details?id=kr.co.hlds.disclink.platinum&hl=en&gl=US) (Can also burn discs)

IOS [File Browser Professional](https://apps.apple.com/us/app/id854618029?app=itunes&cn=00)
