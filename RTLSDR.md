# RTL SDR

RTL SDRs are one of the most cheep and generic USB 2.0 Software Defined Radio (SDR) devices on the market while not enough sampling for video has become quite useful for hifi decoding and calibration.

![Nooelec RTLSDR V5](assets/images/Hardware/RTLSDR-3rd-Party-Sony-ILCE-7RM3-2023.03.04-22.25.45.jpg)

# Real-Time HiFi-Decode 

These 2 GNU Radio Scripts (NTSC/PAL) will automatically connect to the RTLSDR and use it as a RF input, this script is capiable of real-time sound playback alongside decoding to a 24-bit 48khz FLAC file and outputting a FM 8msps 8-bit u8 file.

This allows for fine adjusting of tracking before doing a full capture.

[Example FLAC File Output](https://drive.google.com/u/1/uc?id=1DHR3vZYgDFcDiITpXyChp5JhdPWVKOIM&export=download)

## RTL SDR Driver Winodows Install

The RTL SDR (and clones) will show up as "Bulk-In, Interfrace (Interface 0)

Simply select the device, then click install WinUSB.

[Zadig Tool Download](https://zadig.akeo.ie/)

![Driver Install](assets/images/GNU-Radio/zadig-No-Driver-Installed.png)

## Usage 

Connect an RTLSDR to the HiFi Test Point on your VCR. 

Simply run GNU radio companion then file --> Open --> Select the NTSC/PAL Script

<kbd>F6</kbd> Will run the script.

<kbd>F7</kbd> Will stop the script. 

The FM RF output is defined by the `File Sink` 

The FLAC audio output is defined by the `Wav File Sink`

![RTLSDR HiFi Output Modules](assets/images/GNU-Radio/GNU-Radio-HiFi-Decode-Output-Modules.png) 

Dubble Click on a module to open it and edit output location.

You need to set the output location, dubble click on a module and set the location you wish to save your files to, be sure to name them diffrently each time or the script will overwrite the previous file.

![RTLSDR HiFi Output Location](assets/images/GNU-Radio/GNU-Radio-HiFi-Decode-Output-Location.png) 

## The Scripts

The two `.grc` GNU radio scripts are provided below.

[RTLSDR HiFi NTSC Download](https://drive.google.com/uc?id=1DFdm2zgPnR6fxxDzJgTO0SHLCmLlsjuo&export=download)

![](assets/images/GNU-Radio/GNU-Radio-HiFi-Decode-NTSC.png)

[RTLSDR HiFi PAL Download](https://drive.google.com/uc?id=1DDvQH6GuRWzJOi4usA9-06BKMpcsDVF6&export=download)

![](assets/images/GNU-Radio/GNU-Radio-HiFi-Decode-PAL.png)

## RTL SDR Sample Rates

The max sample rate of the RTLSDR is 3.2MSPS or 1.6Mhz of bandwith.

3 sample rates work with the script before it starts skipping
RTLSDR Rates In GNU Radio

`250000.000000`, `1024000.000000`, `1536000.000000`, `1792000.000000`, `1920000.000000`, 
`2048000.000000`, `2160000.000000`, `2560000.000000`, `2880000.000000`, `3200000.000000`.

## Working sample rates for Real-Time HiFi-Decode PAL (GNU Radio)

1   MSPS = `1024000.000000`

1.5 MSPS = `1536000.000000`

1.9 MSPS = `1920000.000000`

## Credit 

Credit goes to [Adam R](https://github.com/AR1972) for creating these scripts and to [Tony Andersan](https://github.com/tandersn) for R&D. 

