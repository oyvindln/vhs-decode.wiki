# RF-Tap Location Types

The types of RF tapping to understand what your capturing you need to understand there are several locations to tap a VCR for video, audio, control & potentially timecode off the audio channels [[004-The-Tap-List|004-The-Tap-List]] has all relevant data on the physical points located on current VCR's

The Signal Range of any usable information across all formats of VHS is approx 250khz-8mhz.

Name of signals for tapping RF C and RF Y also called ''ENV'' on test points are candidates with RF C being the current go-to default tap as it has full signal in most cases but more in-depth testing on a per-VCR basis is needed.

1. Post Control/Head Amplifier

As higher-end units normally have their control and amplification unit on a removable board of note the Panasonic K-Deck (FS-200/NV-HS1000/NV-HS950/950B etc) allowing you to either run cables directly from said amp before it sends to the rest of the system with some amplification boards being voltage controlled in theory you could have amplified SMA/SMB/BNC soldered male ports on the amp its self allowing for a very clean and self-contained setup.

2. Mainboard & Processing Boards

While audio test points are always findable on the main PCB and demodulator boards many units with higher quality chrominance/luminance Time Base Corrector and 2D/3D noise processing boards separately have a full array of test probe points that can also be better flittered and have higher amplification.

3. Direct Head Drum

This method will require either a modified control board or an external amplifier as its the True Raw untouched unamplified signal and is only intended for testing and development easier to do later generation VCRs that expose the solder points with topside control boards allowing for ease of direct solder tap to a 50Ohm SMB or DIN 1.0/2.3 connectors to be run off of said points to amplifiers for capture.

# Tap Point Names
RF Y, RF C, RF Y+C, ENV, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE

Pro Decks: Some have external RF output for duplication use these ports need further testing.

These are all valid points for tap testing and creating amplified or non amplified BNC backports.

# Types of Cable and Connectors

The only set standard here is 50Ohm, but RG174/RG316/RG58/LMR-400 is cheap per meter and effective and broadly obtainable in bulk or via off-shelf cables so that's the reference this wiki will be using.

Full-BNC is the best for fixed backports with a locking and reliable connector used in everything from 60's communications gear to current day cine cameras.

Micro-BNC or DIN 1.0/2.3 Is the smallest locking knock safe connector seen on portable equipment. (Reference Part Number: 45K201-400L5)

SMA is a flat external sided, threaded locking connector found in almost all common consumer RF devices such as 4G/Handset radio units.

SMB is the lesser-known but its a tighter than TS-9 style non-locking connector

# List of Amplifier's

While there are few benefits for maintaining signal level for most tapes there is benefit's for extended cabling and using 0/6db off gain on the CX  cards for cleaner RF captures & VCRs with a low signal output from a test point.

Listed below are chips that are available for off-shelf part use and premade boards are widely available.

1. Analog Devices Dual Channel OPA AD605

2. Analog Devices Linear Technology LT1252 Low-Cost Video Amplifier

3. Texas Instruments OPA657
