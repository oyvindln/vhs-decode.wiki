## Read the Readme


This may sound all too common but the basic full setup of the software side is all on the readme's it does not take more than an hour to go over the readme as all and setup the software its fairly copy-paste read copy-paste.


## Decode Software 


[Linux Install Docs](https://github.com/oyvindln/vhs-decode#installation-and-running-the-software-on-ubuntudebian)

[Windows Install Docs](https://github.com/oyvindln/vhs-decode/wiki/Windows-Build)

[MacOS Install Docs](https://github.com/oyvindln/vhs-decode/wiki/MacOS-Build)

---------

[Universal Command List](https://github.com/oyvindln/vhs-decode/wiki/Command-List)


## Linux/WS2 Basic Operations Guide


For non-Linux users we are now recommending [Linux Mint Mate Edition](https://www.linuxmint.com/download.php) on or with an 500-2TB SSD either SATA or NVME for users familiar with windows only here is a [simple install guide](https://www.wikihow.com/Install-Linux-Mint) from a usability and documentation perspective is the same as Ubuntu with better stability and its intended as a fluid as possible windows user switch over environment

(If you have an DomesDayDuplicator you don't need to care about Linux past WSL2 or a Virtual Machine and 3-4 commands for the most part, if you have 2 duplicators you can do 100% plug & play virtual machine based workflow for Video RF and HiFi RF)

A "directory" is simply a folder in the system.

`cd`  To enter into an directory

`cd ..` To go back an directory

In WSL2 & most Linux install use cases open an terminal and paste `cd vhs-decode` is the only non decode software command needed to remember after setup as this enters into the directory rest is as simple as copy paste edit commands and drag and drop file handling you just need a text editor to edit your commands for copy paste.


## Naming Your Captures


Its recommend to use the [standardised naming guide](https://docs.google.com/document/d/1MZkBUmwyugljB2uJONPhKLsbcQLz2Q5Glr98EF31XbI/edit?usp=sharing).


# Quick Capture & Process Basics


## DomesDayDuplicator "DdD" Setup


GUI is simple for the DdD it tells you how long it runs just to make sure it's in 10-bit packed mode.

Capture runtime limiting and capture time with storage space available is shown in the GUI application.

<img src="https://github.com/happycube/ld-decode/wiki/assets/hardware/Domes-Day-Duplicator-Capture-App-Live-Capture.gif" width="400" height=""> 

Compressed data output file extension .ldf


### Software Control Options:


40 MHz 16-bit Signed Scaled  Output is `.raw` **(Recommended Mode To Use For HiFI Currently)**

40 MHz 10-bit Packed Unsigned Output is `.lds` **(Recommended Mode To Use)**

10 Mhz 10-bit Packed Unsigned (4:1) for CD/HIFI capture Output is `.cds` (no support do **not** use this option)


### Compress Capture Down


(replace <capturename> with the name you wish to use with your media capture)

Run `ld-compress <capturename>.lds` in Linux/WSL2 with your .lds file in the vhs-decode directory.

For windows there is compression scrips with .bat files drag and drop to compress files.


## CXADC (Stock 28mhz Card)


**Note!** Requires a hardware installation of Linux on a desktop or laptop with external PCIE abilities.

Follow [CXADC](https://github.com/happycube/cxadc-linux3) & the [CXADC Wiki](https://github.com/happycube/cxadc-linux3/wiki) and install the driver after physically installing the CX card.

Open the terminal inside the CXADC folder, and connect your input.

We recommend [Linux Mint](https://www.linuxmint.com/download.php) on or with an 500-2TB SSD either SATA or NVME for users familiar with windows only here is a [simple install guide](https://www.wikihow.com/Install-Linux-Mint)

Any standard decent office PC from the last 14 years should be powerful enough to capture, decoding will run on anything.

(Windows driver support will hopefully be implemented after [GUI development](https://github.com/tandersn/cx_capture_app) is finished)

Run through the readme and install all everything.

`./leveladj` sets the gain level best to start the tape a few seconds in to set the gain then rewind and begin full capture.

In technicality, the 16-bit unsigned scaled output is recommended over 8-bit to make the most of the 10-bit ADC chip for initial captures, however for space-saving 20msps 8-bit is a treading standard on the CX Cards and works just fine in current practice for standard VHS/Betamax and even less is required for HiFi signals around 10msps so an RTLSDR can be used for that.


### Compress Capture Down


## [FLAC Compression Command List](https://github.com/happycube/cxadc-linux3/wiki/FLAC-Compression-Guide)


This has a full list of commands for each sample rate note **do not use 35mhz 8-bit** as it's just upsampling wasting space.


# Quick WSL2 Use


Stock install location in Windows File Explorer:

`\\wsl$\Ubuntu-20.04\home\your user name here\vhs-decode`

Move data into the directory or capture it in the directory

Open your WSL2 terminal example Ubuntu 20.04

`cd vhs-decode` (Press Enter)

For DdD Use:

`vhs-decode --debug -t 8 -tf VHS -p --recheck_phase YourTapeName.lds YourTapeName`

Compress the .lds to FLAC with

`ld-compress YourTapeName.lds`

Output will be YourTapeName.ldf

For CXADC Use: (Edit based on your capture setup config)

`vhs-decode --debug -t 8 --cxadc --tf VHS -p --recheck_phase YourTapeName6.u8 YourTapeName`

Quickly Export to Video

Linux/MacOS

    python3 tbc-video-export.py YourTapeName

Windows

    tbc-video-export.exe YourTapeName

The resulting output is:

`YourTapeName.mkv`

In interlaced FFV1 10-bit 4:2:2 Top Field First.

## Fine Adjustments


With VCRs assuming no major issues you have 2 main controls physical tape guides and digital tracking IC the tracking is normally manipulatable via a knob on a pro deck and channel up/down on prosumer deck fronts, or via remote if you have the remote, however, if its physical guides not aligned you will need to adjust them until the tape plays within spec.

A CRT is generally recommended as you can view tapes directly without any need for any digital processing/stabilisation however this is a manual observation method and consumer CRTs with under scan modes are a recommended minimum as most consumer units have cropped edges/bottom head switch area of the video so Sony/JVC PVM/BVM style monitors with there horizontal/vertical shift and under scan modes are preferable, but any old later Sony Trinitron, for example, should work.

<img src="assets/images/Hardware/HV-Shift-WSS-16.9-Sony-ILCE-7RM3-2023.02.01-12.33.43.jpg" width="400" height="">


## RF & Reference Capture Setup


**Note!:** With a 10~100uf capacitor in-line you should be able to capture RF and conventional normal baseband i.e CVBS output at the same time.

Having a conventual capture for reference is very useful to understand the state of a tape and possible errors like tracking, so a one-run capture is better than staring into a CRT/Monitor over and over as well, if you don't have an integrated TBC then you may want to acquire a Panasonic DMR-ES10 or ES15 to act as one on external link passthrough mode (if no remote press eject then external link up/down) you can have a complete setup for around 50USD or less.

When the term "tap point" is used think signal output connection point, a cable soldered at a test point or signal path point using a cable like RG316 or RG178 to a BNC or SMA connector, or simply a BNC hook probe.

The **middle wire is signal** and the **outer wrapping wire is ground** coax is much loved as it provides basic RF shielding and is not only cheap but universally available worldwide.


## RF Tap points


On most VCRs you have test points next to each other or by the conventional video outputs, if you're going to modify your consumer/prosumer VCR its worth installing a couple more BNC or SMA pigtails to signal points and the common ground point, for SCART only decks this is an opportunity to add CVBS in/out etc.

Test points normally will be called the following:

`RF Y, RF C, RF Y+C, PB, V RF, V ENV, ENV, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE` - Video RF

`RF-Out, A-RF, HIFI RF` - Audio RF

Don't forget about **Ground** - There is normally always a common ground point nearby or ground shield that can be soldered to as a ground all RF needs a return path proper grounding matters!


# Storage Solutions!


Allocate 500GB to 2TB of storage 100MB/s Write Speed Safe Minimum.

For affordable local storage:

WD (Western Digital) make EasyStores/Elements lines

Seagate makes Desktop/Backup lines

These are great mass storage drives, however, do not use the included USB caddy and you may need a simple Molex to SATA power adapter due to power pinning standards used on the drives to use on desktops, USB caddies are not preferred for mass storage nor is keeping it some ware it can be physically knocked common sense and keeping critical equipment off USB is hand in hand as USB bus data is a shared system ware as SATA to SATA is direct and unaffected, however, if using USB don't use the included adapter as that makes the drive crippled in terms of being able to use it in a desktop it after the fact without copying or deleting all the data off.

There is a ["shucking"](https://www.ifixit.com/Guide/How+to+Shuck+a+WD+Elements+External+Hard+Drive/137646) community around these drives due to the low cost per gigabyte new 14TB+ units should be server-grade drives as some 8TB drives are now lower grade on the WD side.


#### Cloud Services That are cost-effective per month

[Backblase](https://www.backblaze.com/cloud-backup.html) Personal Backup Plan *7USD/m

However, for testing and examples or issues you encounter feel free to store them on the [Public Shared Drive](https://drive.google.com/drive/folders/1lzQWdFFfVclEQUDbuwngro0MCusOgPM6?usp=sharing) please be sure to read and use the [Submission Guidelines Naming System](https://docs.google.com/document/d/1MZkBUmwyugljB2uJONPhKLsbcQLz2Q5Glr98EF31XbI/edit?usp=sharing).


## Creating Archives and Preservation

[Media Archive Guide](https://github.com/oyvindln/vhs-decode/wiki/Media-Archival-Guide) & [LTO Tape Information](https://github.com/oyvindln/vhs-decode/wiki/LTO-Liner-Open-Tape-Guide)

Currently, we only have M-Disk & DataLifePlus, DM Archive as a solid archive format widely alliable using the standard Blu-Ray format 25GB SL, 50GB DL, 100GB TL (and DVD 4.7GB) also 128GB Sony these discs are not affected by humidity/thermal shifts/radiation and magnetic forces if stored in a crush-proof environment these disks will last better then factory stamped non-dye disks decades if not upto "1000" years when the polycarbonate plastics start de-bond.

Once written all modern DVD/BluRay readers/writers & players support the UDF data format, which can be read on PC/Mac/Linux/Android and even IOS with some select Blu-Ray readers that have file system traslation modes.

[Amazon US](https://www.amazon.com/gp/product/B017H13DFS/) / [Amazon UK](https://www.amazon.co.uk/gp/product/B011PIJPOC/) has a constant supply.


# Reference Diagrams

[Diagrams Visuals Page](https://github.com/oyvindln/vhs-decode/wiki/Diagram-Visuals)

**Note!** open the image in another tab or download it to view full scale in case of viewing issues.

<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/graphics/VHS-Decode-Continuous-New-2023-Consumer-Workflow-16-by-9.png" width="800" height=""> 
