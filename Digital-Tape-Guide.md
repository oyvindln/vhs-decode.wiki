# Digital Tape Guide


Why? because while digital tapes are the least complex for ingest they still require care in post, and people have asked enough to warrant adding such a guide that covers it all.


## Idiot Proofing 


> [!IMPORTANT]  
> **Please use the "Save" tab when handling tapes** in camcorders as it's too easy to wipe and or break segments by overwriting timecode/datecode information that will be gone forever.

<img src="assets/images/meterials-handling-guide/Sony_ILCE-6000_2023.07.24_13.46.14.JPG"  width="300" height="">

> [!WARNING]  
>**NEVER hot plug DV cameras** This means always power them off before hooking up to a PCI/PCIe/Native FireWire port, this is not an issue with Thunderbolt adapters that are current limited, but full spec ports can send 12V 5A the wrong way so be careful...

> [!WARNING]  
>**`The only "Firewire to USB" devices are the old Pinnacle Studio USB 2.0 units`** anything that's just a generic Chinese cable could damage your device, some select Panasonic models could use USB Mini-B transfer but never used the firewire port in that manner and the `Sony DCR-TRV75E` is the only exception... 

<img src="assets/images/meterials-handling-guide/USB-FireWire-Cable.png"  width="200" height="">


`i` = Interlaced 

`p` = Progressive 

`FW` = FireWire `FW400` is 400MB/s and `FW800` is 800MB/s for example. 

`SDI`  = Serial Digital Interface


# Digital Tape Format Types


## FireWire Based


DV & MiniDV: `DV`/`DVCam`/`HDV`

<img src="assets/images/meterials-handling-guide/DV_Cassettes.gif" width="200" height="">

Panasonic DVC: `DVCPro / D7`/`DVCPro50`/`DVCProHD`

(25Mbps DV 4:1:1 in both 525/59.94 and 625/50 formats)

<img src="assets/images/meterials-handling-guide/DVC_Cassetes.png" width="400" height="">

Sony MicroMV: Smallest Digital Tape Format (MPEG-2 12mbps)

<img src="assets/images/meterials-handling-guide/MicroMV-front-1.jpg" width="200" height="">

Sony 8mm: `Digital8` (DV25 Codec)

<img src="assets/images/meterials-handling-guide/Sony_8mm_Format.jpg" width="400" height="">

VHS: `D-VHS` (There is Encrypted & Unencrypted tapes)

<img src="assets/images/meterials-handling-guide/D_VHS.webp" width="300" height="">

Sony: `XDCAM Optical`

This format had USB/FireWire digital interfaces.

<img src="assets/images/meterials-handling-guide/Sony-PD23SL-XDCAM-Professional-Disc.png" width="150" height=""><img src="assets/images/meterials-handling-guide/sony_pfd50dlax_pfd_50_xdcam_professional_disc_1248450.png" width="150" height=""><img src="assets/images/meterials-handling-guide/sony_pfd100tlax_pfd_100_xdcam_professional_disc_1248451.png" width="150" height=""><img src="assets/images/meterials-handling-guide/sony_pfd128qlwx_quad_layer_write_once_disc_xdcam_1248452.png" width="150" height="">


## SDI Based 


Sony Beta: `Digital BetaCam`, `BetaCam SX`, `D10 MPEG IMX`

<img src="assets/images/meterials-handling-guide/Sony_Beta_Type-Lineup.PNG"  width="300" height="">

Sony: `D1` (4:2:2 Digital Component SD Video)

<img src="assets/images/meterials-handling-guide/Sony_D1_Tape.jpg"  width="300" height="">

Ampex/Sony `D2` (4:2:2 4fsc Digital Composite) (NTSC is 143Mbs, PAL is 177Mbs)

<img src="assets/images/meterials-handling-guide/Sony_D2L208M_D2L_208M_Digital_D2_Tape.jpg"  width="300" height="">

Panasonic/NHK: `D3` (4:2:2 4fsc Digital Composite) (NTSC is 143Mbs, PAL is 177Mbs)

<img src="assets/images/meterials-handling-guide/Panasonic_D3_Tape.jpg"  width="300" height="">

`D5` (4:2:2 Digital Component SD Video)

D5 is the same form factor as D3 but 4:2:2 component SD - 10-bit at 13.5MHz and 8-bit at 18MHz (which was designed for 16:9 SD - but never really used).

<img src="assets/images/meterials-handling-guide/D5_Tape.jpg"  width="300" height="">

`D6` Uncompressed 1920x1080 Progressive/Interlaced 3/4" HDTV format

<img src="assets/images/meterials-handling-guide/D6_HDTV_VTR_tape.jpg"  width="300" height="">

Sony: `HDCAM` (`D11`)

<img src="assets/images/meterials-handling-guide/HDCAM_Tape.jpg"  width="300" height="">

Sony `HDCAM SR` 

<img src="assets/images/meterials-handling-guide/HDCAM_SR_Tape_459x343.jpg"  width="300" height="">



------------------



# Data Cartridges


There is 3 types here Tape, Optical, Solid State, these hold data in a file system manner rather then video/audio only.

Ampex: DST Large/Medium/Small 

Sony: DAT, DLT, SDLT, DTF, AIT, SAIT, SAIT-2

Sony: Sony Optical Disc Archive

IBM: LTO 1~9+ (LTO8 Current) (Most common for the last 20 years)

IBM: IBM 3592 (There own version of LTO currently upto 20TB)

Tandberg: RDX (SSD Hot Swap desktop system)


# Workflow Overview 


There is 4 key steps in the digitisation and ingest process.

- Identification & Notation 
- Metadata Logging.
- Initial Ingest 
- Inspection & Quality Control "QC"
- Archival & Mastering


## Format Resolution & Framerate Standards


PAL SD: 720x576  (625i25) (25fps in 50 fields or 50i)

NTSC SD: 720x480 (525i29.97) (29.97fps in 59.94 fields or 59.94i)

PAL IMX: 720x608

NTSC IMX: 720x512

HDV 1080: 1440x1080i / 1440x1080p (25i/29.97i & 25p/29.94p Sony/Cannon) (24p Pulldown)

HDV 720p: 1280x720p (25p/29.94p & 50p/59.94p Panasonic/JVC/Cannon) 

Full-HD: 1920x1080i / 1920x1080p (25i/29.97i) (25p/29.97p/50p/59.94p/60p) (24p Pulldown)


## Format Notes


Interlaced Field Order: Is nearly always BFF with digital tape formats, normally TFF with analogue tape formats.

Timecode is always `Sub-Code Timecode` unless Final Cut is used for import or it is run through Adobe Media Encoder then it's converted to `QuickTime Timecode` which is clear to all editing and metadata tools.

With DV/MiniDV Audio is either `12-bit 32khz` or `16-bit 48khz` normally in Stereo but most formats has 4 PCM digital channels like analogue tape could have with Linear+HiFi.

(32khz 16-bit is an very annoying standard when 16-bit 48khz is available)

Pro Audio is normally `16-bit 48khz` / `20-bit 48khz` / `24-bit 48khz`.

Colour Space: NTSC `smpte170m` / PAL `bt470bg` / HDTV `bt709`

Full MiniDV and Digital8 tapes will be 19.5GB to 20.1GB of data so you can use a single 25GB M-Disc per tape with a full suite of tools included or ECC data.

HDV era equipment normally has HDMI output `4:2:2 8-bit` for live feeds off the sensor, scaled to 1920x1080 from 1440x1080 however this is not original steam data for recorded media as such camera's, there is also a lack timecode over HDMI which was standardised around 2010 and all newer equipment started to support it.,

`Video8`/`HI8` will be converted to a DV25 stream inside a Digital8 camcorder or deck with backwards playback support though RF capture is better for preserving these formats and S-Video is recommended for standard capture, but the DV25 FireWire stream method extracts RCTC date/timecode data to standard ancillary streams.

The Bitrate of DV/HDV is 25-30mbps only thing that changes is DV/DVCam codec is the chroma-subsampling which is 4:2:0 PAL / 4:1:1 NTSC and HDV however uses MPEG2 and 4:2:0 only and of note DVCPro50 (50-60mbps) uses 4:2:2. 

**Sony, Sharp, JVC, Cannon** - Adopted `DV`/`DVCam`/`HDV`

**Panasonic** - Created & Adopted `DVC`/`DVCPro`/`DVCPro50`/`DVCPro100`/`DVCProHD` (Slightly bigger then MiniDV tapes)


# Capture Workflows


Camcorder/VCR --> FireWire --> Computer/Recorder --> Digital File Stream --> `.dv` or `.avi` files --> DVrescue Dropout & Error Analysis `.xml` --> Notes logbook.txt --> Archival To Optical.

Camcorder/VCR --> SDI Interface --> Computer/Recorder --> V210/PCM File (In AVI, MOV, MXF) --> Lossless Compress to FFV1/FLAC (.mkv)

(With V-Record this can be directly FFV1/FLAC saving time and space)

Its that simple, how the file is handled either to a untouched or muxed state is dependent on software used `.dv`, `.avi` are DV & HDV uses `.m2t` for original untouched audio and video streams.

With DV/HDV if files are saved to `.mov` & `.mkv` they are being muxed, the best example is files transferred with Final Cut which breaks each recording into a separate file by date and muxes the original date an timecode to QuickTime TC in the `.mov` container and audio saved in `32-bit` rather then original.


## Data Sizes


The DV codec known as DV25 is 25mbps to 30mbps 4:2:0 PAL and 4:1:1 NTSC.

DV-Large - (29.7GB) - 50GB Optical Disc

DV-Medium - (16GB) - 25GB Optical Disc

MiniDV/Digital8 (14GB SP / 21.3GB LP) - 25GB Optical Disc


# Capture Hardware 


There is only 3 Interfaces of note.

- FireWire (PCIe/Express Card/Thunder Blot Adapters)
- SDI (PCIe/USB Interface Devices)
- USB


## Firewire Transfer Based Tapes


DV/DVCam/DVCPro etc 

`FireWire Data Trasfer` --> `File On System` --> `Analyse` --> `Split By Date Information` --> `Mux or Transcode to MXF Archive`.

HDV/DVCProHD 

`FireWire Data Trasfer` --> `.m2t File On System` --> `Split By Date Information` --> `Mux or Transcode to MKV Archive`


# FireWire Hardware 


FireWire is technically called `IEEE 1394` but also is called `DV`, `i. LINK` on or by consumer products and manuals. 

It has 3 cable/port types `FW800 - 9 pin` / `FW400 - 6 pin` / `FW400 Mini - 4 pin` 

This standard carries both data and upto 12v 3A of power **this is why hot plugging can kill equipment.**

VCR/VRT & Prosumer Camcorders: `FW400 - 6 pin`

Consumer Camcorders & Compact Devices: `FW400 Mini - 4 pin` 

FW400 = 400mbps

FW800 = 800mbps 

<img src="assets/images/Hardware/FireWire_Chart.png"  width="300" height="">

Interface can do & 400mbps for 4pin and 800mbps for 9pin.


### Laptops with FireWire


Apple MacBooks

<img src="assets/images/Hardware/MacBook-Ports-Across-Genarations.png"  width="300" height="">

> [!NOTE]  
> ThinkPads, AlienWare and outhers pre-2014 era mainly had FireWire 4pin mini and some had 6-pin late 2000s and early 2010 pre-build desktops also may have firewire built-into the motherboard.  

> [!CAUTION]  
> - macOS 12 Monterey and earlier: These versions have the last supported FireWire CoreAudio driver and should work with FireWire devices.
>- macOS 13 Ventura: Apple discontinued the FireWire CoreAudio driver, so FireWire devices no longer function.
>- macOS 26 Tahoe (and later): This version completely removes FireWire support, with devices no longer being recognized by the operating system, even when connected via Thunderbolt-to-FireWire adapters.
>- Apple M1 Lineup being the last safe "modern" macOS 12 Montere devices.
------------------


### Mac: 


Older Units have FireWire 400 & 800 newer units will need to adapt from ThunderBolt.

`USB Type-C Thunderbolt 3 to Thunderbolt 2` --> `Thunderbolt 2 to Firewire 800` --> `Firewire 800 9pin to 400 4pin Cable`


<img src="assets/images/Hardware/Apple-TB3-TB2-FireWire-800-Adapter-Sony-ILCE-7RM3-2023.08.18-04.05.16.JPG"  width="500" height="">
<img src="assets/images/Hardware/FireWire-800-to-400-pin.jpg"  width="200" height="">

These also work on some Windows PCs with ThunderBolt 3 today.

> [!NOTE]  
> These are now discontinued so may be scalped for much over there original 20~35USD MSRP. 


### Windows, Linux & Hackintosh: 



`StarTec Firewire 400 cards PCIe 1x` | `Generic TI based Firewire 400 cards PCIe 1x` | `ExpressCard to Firewire (1x PCIe).`


<img src="assets/images/Hardware/StarTech-Firewire-400-Card.png" width="300" height=""><img src="assets/images/Hardware/Generic-Firewire-800-&-400-Combo-Card.png" width="300" height=""><img src="assets/images/Hardware/StarTech-ExpressCard-1x-Firewire800.png" width="300" height="">

MiniPCIe ST MPEX1394B3 PCIe-Card 3 Port 1394a, 1394b Firewire

<img src="assets/images/Conventional/STARTECH_MPEX1394B3_01.jpg"  width="300" height="">


`Pinnacle Studio USB 2.0 to Firewire (Windows XP Only)`

<img src="assets/images/Hardware/Pinnacle-710-USB-2.0-Externals.png"  width="300" height="">


### External Recorders:


Firewire interface is like HDMI/SDI its a constant video stream with an added play/advance/rewind command system during its final production run days of 2007-2010 external dedicated units came out to upgrade camcorders to CFast/CompactFlash cards to match there card based workflow counter parts.

`Sony HVR-MRC1 - DV/HDV FireWire 400 Recorder`

<img src="assets/images/Hardware/Sony-HVR-MRC1-Set.jpg"  width="300" height="">


In simple user terms, this allows you to record its live output or recorded media with data externally via an recorder intended to make a camera a "tape-less" system, like the HVR-MRC1 from Sony taking CompactFlash cards others took CFast which was cable adapted to 2.5" SATA SSD's directly like most current era recorders.

Sony, DataVideo, MCE, SoundDevices all made recorders however the cost of these units are very high (200-300 USD/GBP/EUR+) compared to the affordable interface cards and adapters for computer systems.

You can also use a computer to record an live camera feed stream to file, with applications like DVGrab, VLC.


# SDI 


SDI or Serial Digital Interface was the digital switchover format for baseband or composite video systems and became the defacto in the later 90s and 2000s for decks, cameras and all recording and monitoring systems in prosumer to commercial world, with HDMI taking over for consumer.

Digital formats without a direct to file interface, fall into SDI capture territory.

`SDI Out` ---> `SDI Card`  ---> `YUV Stream Out` ---> `YUV File.`

> [!NOTE]  
> There are multiple versions of `SD-SDI` and some standards can not be used today.

SDI also has playout cards to playout to video monitors and dubbing back to tape

`YUV File` --> `SDI Card` --> `Conversion to Composite/S-Video or Compontent`


## SDI Hardware


If you have D1/D2/D3 tapes read this if not, you may ignore it!

Abridged from a conversation with [Stephen Neal](https://discord.com/channels/665557267189334046/665559943461601280/1263398625120096266) - 18/07/2024


As others have said - the `.tbc` file format used for composite storage in vhs/ld-decode is based on the 4fsc format (It is true 4fsc for NTSC sources, but not quite 4fsc for PAL because it has a whole number of samples for every line - 1135 - whereas EBU PAL 4fsc has 1135+(4/625) samples each line (The EBU 4fsc format has one line with 2 additional samples in each field to keep things frame repetitive - because the PAL subcarrier whilst derived from fH like NTSC, doesn't have a whole number of subcarrier samples per line, unlike NTSC) 

(This has implications for playback on a CRT, but digital capture cards can mostly ignore this diffrance, but does not matter for a file based workflow with the ld-chroma-decoder)

All 4 SD-SDI modes are 10-bit capable (4fsc NTSC, 4fsc PAL, 4:2:2 13.5MHz and the little-used 4:2:2 18MHz aimed at 16:9 production, but close-to-all if not all 16:9 production was at 13.5MHz in Europe) - and all SDI modes are uncompressed. (SDTI is the allied standard for carrying compressed media over SDI connections - which is used for codec-native copying between VTRs or Servers without decoding and recoding) 

Technically the 4fsc SDI (A and B variants of SMPTE 259M) support 10-bit depth (just as the 4:2:2 C-variant does) - but neither the D2 nor the D3 VTRs did.  

As they were the only real 4fsc digital sources and destinations (often used as digital islands in otherwise analogue set-ups - as 4fsc digital camera outputs and vision mixer/switchers were quite unusual, and almost unheard of in PAL-land), and as older 2" and 1" analogue VTRs were often limited to 8 bit quality or lower by their integrated TBCs - there was no real driving force for >8 bit sampling for composite.  

A lot of 4:2:2 SD-SDI stuff is also limited to 8-bit (even though the standard supports 10-bit) - so anything that went through a 4:2:2 SDI chain (where vision mixers and DVEs may have been limited to 8-bit) may well also be capped at 8-bit (even if recorded to 10-bit capable Digital Betacam)

So the reality is that if you're capturing content that was edited on 2", 1", D2 or D3 - there's no real point in capturing at a significantly higher bit-depth. D2 and D3 were deemed the gold standard of recorders for composite analogue (and many broadcasters copied their 2" and 1" archive to those formats to preserve it). (Component analogue VTRs like Betacam SP and MII were used in composite production too - and they too had 8-bit depth TBCs and CTDM chroma processing on and off tape)

The reality is that there are very few composite sources (other than a live camera output) that would benefit from >8 bit sampling?  The broadcast industry certainly didn't deem it worth using for a potential quantisation noise reduction (the sources are noisy enough that your benefits of reducing quantisation noise are likely to give you minimal returns)


## PCIe Desktop (Windows, Linux & Hackintosh):


`Blackmagic Decklink Recorder`

Cheapest most readily available SDI/HDMI capture cards with modern drivers.

> [!WARNING]  
> The monitor out/playout modes for the decklink 4k video formats have to be V210/DVCPro50/ProRes or similarly compliant flagged formats.

<img src="assets/images/Conventional/blackmagic-decklink_mini.png" width="400" height="">


`AJA Kono 3 (New and older lines)`

<img src="assets/images/Conventional/aja_kona_3_&_breakout_box.jpg" width="500" height="">


`Magewell PCie Cards`

## USB 3.0 (Universal)

[U-TAP SDI - AJA](https://www.aja.com/products/u-tap-sdi) | [Magewell USB SDI Gen 2](https://www.magewell.com/products/usb-capture-sdi-gen-2) | 
[Magewell USB AIO](https://www.magewell.com/products/usb-capture-aio)

<img src="assets/images/Conventional/AJA-U-TAP-SDI.png" width="300" height=""><img src="assets/images/Conventional/Magewell-SDI-USB.PNG" width="300" height=""><img src="assets/images/Conventional/Magewell-USB-Capture-AIO.PNG" width="300" height="">


## Mini-PCIe/M.2 


These are capture cards ideal for embedded systems, modified laptops or compact PC systems.


`Blackmagic SDI/HDMI mPCIe & M.2` | `Magewell M.2 Eco SDI`

<img src="assets/images/Conventional/decklink_micro_mini_pcie_m.2.png" width="300" height=""><img src="assets/images/Conventional/Magewell_Eco_Capture_Quad_SDI_M-2_2.png" width="300" height="">


## Thunderbolt:


*Normally limited to macOS, with newer software and TB3/TB4 laptops windows support is appearing for Windows.

`Blackmagic Ultra Studio (Thunderblot 3)` | `Blackmagic Ultra Studio HD (Thunderblot 3)`


<img src="assets/images/Conventional/blackmagic_ultra_studio_mini.png" width="300" height=""><img src="assets/images/Conventional/blackmagic_ultrastudio_hd_mini.png" width="300" height="">


## Dedicated External Recorders


This is more a if you have one it works option as SDI input recorders that can do ProRes/DNxHD/HEVC 10-bit 4:2:2. 


> [!IMPORTANT]  
> **Capture via a desktop is more practical and more codec flexible as there is no lossless compressed options outside of 4444XQ on most units.**


[AJA Recorders](https://www.aja.com/products/ki-pro-ultra-12g) | [Atomos Recorders](https://www.atomos.com/) |  [Blackmagic Recorders](https://www.blackmagicdesign.com/products/blackmagicvideoassist)


<img src="assets/images/Conventional/aja_ki_pro_ultra_12g.png" width="300" height=""><img src="assets/images/Conventional/Atomos-Shogun-Flame.png" width="250" height=""><img src="assets/images/Conventional/Blackmagic_Video_Assist_7_Inch_Pannel.png" width="300" height="">



# Capture & Archive format


## Initial Capture


With SDI capture workflows the defacto standard is V210 YUV 4:2:2 Uncompressed in the AVI container alongside PCM 24-bit 48khz audio.

HDCAM/HDCAM SR when used in a master tape setting, can have 4:4:4 content this can be ingested with V410/R410 or sometimes even ProRes 4444XQ. 

SDI to HDMI workflows are generally to be always avoided as this will destroy all ancillary data in the conversion, such as timecode.


## Archival Formatting


Most users getting into SDI may not have a higher end workstation able to encode lossless compressed codecs in real-time using software like V-Record/VirtualDub2 so will require re-muxing to a archive suitable format after initial ingest capture.

`Video: FFV1 10-bit 4:2:2 or 4:4:4` - Lossless Compressed (This can be dropped to 8-bit depending on origin)

`Audio: FLAC 24-bit 48khz` - Lossless Compressed 

The container formats used in archives today is either `MXF` or `MKV` if your going for consumer/public archive MKV is fine, if you need production ready files ready to edit across the spectrum of available tools or are in broadcasting MXF is more suitable, these are just wrappers that hold your data tracks.

Its upto weather you need more editing/broadcasting software support or just want to keep in-line with most media archives.


# Transfer Software 


SDI Based Systems:

This normally falls native capture applications from the hardware makers i.g AJA, Blackmagic Media Express or VirtualDub2, Blackmagic cards can also use FFmpeg directly with software like [V-Record](https://github.com/amiaopensource/vrecord/tree/main/Resources/Documentation) or FFmpeg Command line.

FireWire:

There is a lot of software for interfacing with FireWire cameras and tape decks and some are better then others or might or might not work depending on your operating system version or particular FireWire card.


<details closed>
<summary>Universal</summary>
<br>


[FFmpeg](https://ffmpeg.org/) - Direct Muxing & Encoding - Command Line & Bash Scripts

[AMCDX Video Patcher](https://mogurenko.com/2021/01/29/amcdx-video-patcher-v0-6-7/) / [Archive Download](https://drive.google.com/open?id=1oZbpRDxrBZlvx-nl1FgK722InqhyeLKC) (PC/MacOS/Linux) - Metadata Correction 

<img src="assets/images/Post-Processing/AMCDXVideoPatcher_Digital_Tape_Guide.png"  width="400" height="">

[DVRescue](https://mediaarea.net/DVRescue) - Hit and miss for "working out of box" its meant to have a full suit of tools but as of writing this guide only analysis features have worked.

[LossLess Cut](https://github.com/mifi/lossless-cut)

Cutting, Splitting, Splitting by Date Code (Takes DVanalyse Data)

<img src="assets/images/Post-Processing/LosslessCut_DV_Split_Media.png"  width="400" height="">

[DVRescue](https://mediaarea.net/DVRescue) - Analysis & Error Fixing

<img src="assets/images/Post-Processing/dvrescue-gui_damaged_digital8_tape.png"  width="400" height="">

[DVAnalyse](https://mediaarea.net/DVAnalyzer) - Timecode & Date by sub-clip.

<img src="assets/images/Post-Processing/DV_Analyzer_File_Summary.png"  width="400" height="">

[Media Info](https://mediaarea.net/en/MediaInfo) - Metadata Reading

<img src="assets/images/Post-Processing/Mediainfo_Digital_Tape_Guide.png"  width="400" height="">


</details>


<details closed>
<summary>Linux</summary>
<br>

This falls to DVgrab by defacto for most use cases for FireWire digital tape transferring. 

Install DVgrab

    sudo apt install dvgrab

Call and capture with the following command

    sudo dvgrab -i -autosplit[=n] -timestamp -opendml -s 0 -showstatus

`a` rewind
`c` capture 
`p` play
`s` stop

</details>

<details closed>
<summary>Windows</summary>
<br>


[Media Info Lite](https://www.majorgeeks.com/files/details/mediainfo_lite.html)

Lightweight version of media info with context menu option when right clicking files, and easy save to txt for info.

`Adobe Premiere Pro`

<img src="assets/images/Post-Processing/Adobe_Premiere_Pro_DV_&_HDV_Import.png"  width="400" height="">

`Sony Vegas`

Image needed of current Magex suite*

[StaxRip](https://github.com/staxrip/staxrip) a [Avisynth](http://avisynth.nl/index.php/Main_Page) / [Vapoursynth](https://www.vapoursynth.com/) / [FFmpeg](https://ffmpeg.org/) Graphical Scripting Tool. (Windows Only Currently) - Easy QTGMC deinterlacing for Windows users.

<img src="assets/images/Post-Processing/StaxRip_Digital8_Job_Demo.png"  width="400" height="">

`WinDV`

<img src="assets/images/Post-Processing/WinDV_Example_01.png"  width="400" height="">

`Scenalyzer Live 4.0`

<img src="assets/images/Post-Processing/Scenalyzer_Live_4.0_Home_No_Tape.png"  width="400" height="">

`HDV Split`, `HDV Data Monitor`

<img src="assets/images/Post-Processing/HDV_Split_Portable_Capturing.png"  width="400" height=""><img src="assets/images/Post-Processing/HDV_Split_Portable_Sences_Splitting.png"  width="400" height="">

<img src="assets/images/Post-Processing/HDV_Data_Monitor_No_Camara.png"  width="400" height="">

[DV Date](https://www.videohelp.com/software/DVdate)

<img src="assets/images/Post-Processing/dvdate_dvcam.png"  width="400" height="">


</details>


<details closed>
<summary>MacOS</summary>
<br>


`Final Cut Pro`

<img src="assets/images/Post-Processing/Final_Cut_Pro_HDV_Import_2023-08-23_16.38.26.png"  width="500" height="">

Muxes the DV/HDV stream into the `.mov` container with QuickTime TC and automatic by date splitting.

[V-Record](https://github.com/amiaopensource/vrecord/tree/main/Resources/Documentation) - 3rd Party Capture & Control for Blackmagic and DV/HDV systems.

`DVRescue` & `V-Record`

Ingest Control Window

<img src="assets/images/Post-Processing/vrecord_settings_GUI.png"  width="500" height="">

Monitoring Window 

<img src="assets/images/Post-Processing/V-Record-Live-Monitor-1.png"  width="480" height=""><img src="assets/images/Post-Processing/V-Record-Live-Monitor-2.png"  width="480" height="">

</details>


## Processing Ingested Tapes


There are 3 things you can do, 

- `Metadata`
- `Deinterlace`
- `Upscale`
- `De-noising` & `De-blocking` 

Digital tapes carry basic and advanced metadata, from time/date info to real-time frame by frame info on recording settings used such as on HDV camcorders.

Denoising and deblocking is a matter of personal preference as its already digital, so preservation wise it should be left alone unless upscaling for a 2160p timeline etc.

It is recommended when re-encoding lossy codecs like DV/HDV etc to always encode to a 4:2:2 chroma sampled codec like ProRes HQ or FFV1 to prevent any chroma scaling issues.

It's recommended to break files by date cuts, and save each file's metadata with `Media Info` to a .TXT file, so the original metadata is human-readable and better from a asset management perspective.

For SDI capture formats, capture V210 then re-encode to Lossless FFV1 with FLAC compressed audio, unless you have V-Record setup then directly capture lossless compressed to save time.


## Splitting & Chaptering DV Files


With DV files depending on capture you may want to keep these as one single file or split by sub-clip or scenes, generally you want to split by each date change to avoid metadata issues, such as loss of date or timecode information.

The example here is an `.avi` capture (via Adobe Premier Pro) which only breaks files up if the audio settings get changed.


[DVAnalyse](https://mediaarea.net/DVAnalyzer) & [LossLess Cut](https://github.com/mifi/lossless-cut)

`DVAnalyse Tape File` --> `Export DVAnalyse Summary` --> `Import Media & Summary to Lossless Cut`


This is now the first and only fully viable cross-platform workflow that preserves original metadata.

<img src="assets/images/Post-Processing/DV_Analyzer_File_Summary.png"  width="500" height=""><img src="assets/images/Post-Processing/LosslessCut_Import-DVAnlyse.png"  width="600" height="">


Then you can `Export Segments` or `Export Segments as Chapters` in `mkv`


<img src="assets/images/Post-Processing/LosslessCut_DV_Split_Media.png"  width="600" height="">

You can split by markers, or make standard chapters in a single file, It will use the base file name with data appended, ensure your base file name is archive ready before making tons of split files. 

<img src="assets/images/Post-Processing/LosslessCut_Export-mkv.png"  width="600" height="">


<br>


The old but still useful method that's limited to Windows is [DV Date](https://www.videohelp.com/software/DVdate)


<details closed>
<summary> Legacy DV Date Method</summary>
<br>


<img src="assets/images/Post-Processing/dvdate_imported.png"  width="600" height="">

Drag and drop your file into the tool then do `Scenes` --> `Create a scn file by datecode`

<img src="assets/images/Post-Processing/dvdate_create_scn_by_datecode.png"  width="600" height="">

Export this data to text with `Scenes` --> `Export the scences as text` or press `CTRL` + `X`

<img src="assets/images/Post-Processing/dvdate_processing.gif"  width="600" height="">


Export each sub-clip as its own file with `Scenes` --> `Split in Scenes` 


<img src="assets/images/Post-Processing/dvdate_split_files.PNG"  width="600" height="">

The result is all sub-clips are exported by date code.

<img src="assets/images/Post-Processing/Mediainfo_DV_Date.PNG"  width="600" height="">

`Recorded date: 2002-01-05 11:35:36.000`

And so rename the files in this case `Cats_Test_Tape_2002-01-05_11-35-36.avi`

</details>


## Muxing For Archival


There is 2 common container formats for archival today MXF (Material eXchange) & MKV (Mastroska).

These scripts will take your DV tape Files and convert them for archival storage, copy to a text file and save it as a 

- `.bat` For Windows drag and drop the files you wish process onto the script file.
- `.sh`  For Linux and MacOS run them via command line with `./script input_file.xxx` 

Video is 1:1 copy, audio is re-encoded to 16-bit FLAC 48khz.

<details closed>
<summary>Windows Scripts</summary>
<br>

## MKV Scripts

PAL:

``````
:: Create MKV file from PAL SD AVI/DV/MOV files (Muxes TC / Creation Time Data to MKV)
pushd %~dp0
echo Muxing Input to MKV... 
ffmpeg.exe -i "%~1" -c:v copy -c:a flac -sample_fmt s16 -ar 48000 -c:d copy -color_range tv -color_primaries bt470bg -colorspace bt470bg "%~n1.mkv"
echo Done. 
PAUSE
``````

NTSC:

``````
:: Create MKV file from NTSC SD AVI/DV/MOV files (Muxes TC / Creation Time Data to MKV)
pushd %~dp0
echo Muxing Input to MKV... 
ffmpeg.exe -i "%~1" -c:v copy -c:a flac -sample_fmt s16 -ar 48000 -c:d copy -color_range tv -color_primaries smpte170m -colorspace smpte170m "%~n1.mkv"
echo Done. 
PAUSE
``````

HDV:

``````
:: Create MKV file from HDV HD AVI/DV/MOV files (Muxes TC / Creation Time Data to MKV)
pushd %~dp0
echo Muxing Input to MKV... 
ffmpeg.exe -i "%~1" -c:v copy -c:a flac -sample_fmt s16 -ar 48000 -c:d copy -color_range tv -color_primaries bt709 -colorspace bt709 "%~n1.mkv"
echo Done. 
PAUSE
``````


</details>


<details closed>
<summary>Linux Scripts</summary>
<br>

Too Be Added 


</details>

<details closed>
<summary>MacOS Scripts</summary>
<br>

Too Be Added 

</details>


## Deinterlacing


There is a [dedicated sub-doc](Deinterlacing) on the subject of interlaced & de-interlacing

There are 2 options today QTGMC & BWDIF unless your stuck to FFmpeg only then QTGMC is always recommended. 

Deinterlacing with Avisynth/Vapoursynth - [StaxRip Is here with a range of templates](https://drive.google.com/file/d/1ewhcYjIPZByM6CP9sMlvMm2mrULN7ei3/view?usp=sharing).

Deinterlacing with FFmpeg only via [BWDIF](https://ffmpeg.org/ffmpeg-filters.html#bwdif) to ProRes HQ.

Replace `INPUT.xxx` and `OUTPUT.mov` with your input file type and your output file name.

If your not editing the files or playing them on limited hardware use the archival `FFV1` codec & `.mkv` output container format option.

Replace `bwdif` with `bwdif_cuda` if you want to use NVidia GPU accelerated encoding. 



</details>

<details closed>
<summary>BWDIF with ProRes HQ (.mov) (Ready to Edit)</summary>
<br>


PAL:

    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v prores -profile:v 3 -vendor apl0 -bits_per_mb 8000 -quant_mat hq -mbs_per_slice 8 -pix_fmt yuv422p10le -color_range tv -color_primaries bt470bg -colorspace bt470bg -c:a pcm_s16le -ar 48000 OUTPUT_BWDIF_Progressive.mov

NTSC: 


    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v prores -profile:v 3 -vendor apl0 -bits_per_mb 8000 -quant_mat hq -mbs_per_slice 8 -pix_fmt yuv422p10le -color_range tv -color_primaries smpte170m -colorspace smpte170m -c:a pcm_s16le -ar 48000 OUTPUT_BWDIF_Progressive.mov

HD:

    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v prores -profile:v 3 -vendor apl0 -bits_per_mb 8000 -quant_mat hq -mbs_per_slice 8 -pix_fmt yuv422p10le -color_range tv -color_primaries bt709 -colorspace bt709 -c:a pcm_s16le -ar 48000 OUTPUT_BWDIF_Progressive.mov

</details>


</details>

<details closed>
<summary>BWDIF with FFV1 (.mkv) (Ready to Archive)</summary>
<br>


PAL:

    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v ffv1 -coder 1 -context 1 -g 1 -level 3 -slices 16 -slicecrc 1 -top 1 -pixel_format yuv422p10le -color_range tv -color_primaries bt470bg -colorspace bt470bg c:a flac -sample_fmt s16 -ar 48000 OUTPUT_BWDIF_Progressive.mkv


NTSC: 


    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v ffv1 -coder 1 -context 1 -g 1 -level 3 -slices 16 -slicecrc 1 -pixel_format yuv422p10le -color_range tv -color_primaries smpte170m -colorspace smpte170m c:a flac -sample_fmt s16 -ar 48000 OUTPUT_BWDIF_Progressive.mkv


HD:


    ffmpeg -i INPUT.xxx -movflags use_metadata_tags -map_metadata 0 -vf bwdif=1:-1:0 -c:v ffv1 -coder 1 -context 1 -g 1 -level 3 -slices 16 -slicecrc 1 -pixel_format yuv422p10le -color_range tv -color_primaries bt709 -colorspace bt709 c:a flac -sample_fmt s16 -ar 48000 OUTPUT_BWDIF_Progressive.mkv


</details>


## Using FFmpeg with digital tapes 


This shorthand list breaks down the basic arguments used for processing files with FFmpeg.

Audio comes in `48khz 16-bit` & `32khz 12-bit` with 4 channels in PCM uncompressed. 

`-c:a` is Codec Audio & `-c:v` is Codec Video

`-c:a pcm_s16le -ar 48000` For example conforms audio to 48khz

`-c:a flac -sample_fmt s16 -ar 48000` Conforms audio to 48khz FLAC

`-c:v copy` Copy's a video stream

`-c:a copy` Copy's all audio streams

`-c:d copy` Copy's all data streams (If standard)

`-c:a flac` Re-encodes PCM audio to 2:1 [lossless compressed FLAC](https://en.wikipedia.org/wiki/FLAC)

`-color_range tv` defines 16-255 TV Display Levels (Black Range)

`-color_range pc` defines 0-255 Desktop Monitor Levels (Black Range)

`-color_trc bt709` re-maps the colour space for HDTV displays.

`-color_primaries bt470bg -colorspace bt470bg` Defines PAL colour space.

`-color_primaries smpte170m -colorspace smpte170m`  Defines NTSC colour space. 

`-color_primaries bt709 -colorspace bt709` for HDV or HD tapes.

`-bottom 1` & `-top 1` sets bottom interlaced field first or top field first, interlaced frame order flagging.

`-map 1 -map_metadata 0 -c copy -movflags use_metadata_tags` maps mov metadata flags. (files made by Final Cut etc)


## Colr & CLAP Atom Setting


This is for altering the flagging data inside the `mov`, `mp4` & `mxf` containers.

This is the reason why proper mastered media will only show above the active head switch area when displayed on a TV/System with standard video flag support.

AMCDX Video Patcher [Live Link](https://mogurenko.com/2021/01/29/amcdx-video-patcher-v0-6-7/) / [Archive Link](https://drive.google.com/open?id=1oZbpRDxrBZlvx-nl1FgK722InqhyeLKC) This tool is dead simple to use and allows you to correctly flag recordings colour/timecode information, this allows files to be hardware & industry standard software compatible.

Example of a blank and correctly flagged progressive exports for NTSC & PAL using ProRes HQ / V210.
 
| Blank:                                                                                       | PAL:                                                                                                      | NTSC:                                                                                                |
| -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| <img src="assets/images/Post-Processing/AMCDXVideoPatcher_Blank.png"  width="600" height=""> | <img src="assets/images/Post-Processing/AMCDXVideoPatcher_Digital_Tape_Guide.png"  width="600" height=""> | <img src="assets/images/Post-Processing/AMCDXVideoPatcher_NTSC_SD_Flags.png"  width="600" height=""> |


## Preserving Timecode & Flagging 


Ancillary Data can be a pain so `AMCDX Video Patcher` allows us to manually take the metadata values we can read from files with tools like `Media Info` and update the values in our final processed file if it's a `.mov`, `.mp4` or `.mxf`.


The value to read and copy is `subcode timecode` It looks like this:

    Time code of first frame    : 00:02:38:16
    Time code source            : Subcode time code

For DV/DVCam its normally either running time or based of internal time of day clock for HDV however is normally accurate SMPTE HH:MM:SS:FF timecode.

To copy Ancillary Timecode Data use `-c:d copy`

To manually set information with FFmpeg use the following examples

Timecode: `-timecode 01:20:10:00`

Creation Date: `-metadata creation_time="2001-04-29T11:27:04Z"` 

Note this handy `.bat` convert all in a directory script for modern progressive MP4/MOV/M2TS files like XAVC files from Sony A7/A6000 line etc this will transcode PCM audio to FLAC and also copy standard ancillary timecode.


    for %%a in ("*.MP4") do ffmpeg -i "%%a" -c:v copy -c:a flac -c:d copy -map_metadata 0:s:2 -map_metadata 0:s:1 -map_metadata 0:s:0 -y "%%~na.mkv"
    pause


## Archival of Media


For media archival this falls to 

- LTO Tape
- Optical (Blu-Ray)
- NAS/RAID HDD arrays 

Proper cold store archives are key to be made as soon as possible after ingest and inspection, before committing to a large transfer it's best to run the numbers to properly prepare and allocate space for cold storage beforehand. 

For example 1x MiniDV will fit on a 25GB Optical Disc alongside notes and photos of the physical tape.

Blu-Ray / Blu-Ray BDXL 50/100/128GB Archival grade discs are readily available today.


If using only smaller discs you can split files, we recommend [Winrar](https://www.win-rar.com/download.html?&L=0)/[7zip](https://www.7-zip.org/) or on Linux [P7zip](https://p7zip.sourceforge.net/) for this task as it can automatically split files to 20GB for example.

With little or extra space left over on discs this leaves room for ECC data from [dvdsasater](https://github.com/speed47/dvdisaster#readme) and a optical disc tool kit of the software to extract and re-combine split archives for example.

DataLifePlus / M-Disc - Blu-Ray discs are recommended for long term archival due to archival grade plastics bonding and in-organic materials.


# Page End 


Sub-Page [Deinterlacing](Deinterlacing)

Next Page [Media Archival Guide](Media-Archival-Guide)