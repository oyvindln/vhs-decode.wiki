# Windows Native Builds 


<img src="https://github.com/oyvindln/vhs-decode/wiki/assets/images/vhs-decode-gui/VHS-Decode-Windows-Overview-2023.png" width="800" height="">


## YouTube Video

Basic rundown of how to use the workflow:

<a href="http://www.youtube.com/watch?feature=player_embedded&v=Xb128g617sg" target="_blank">
 <img src="http://img.youtube.com/vi/Xb128g617sg/hqdefault.jpg" alt="Watch the video" width="500" height="" border="" />
</a>

## Downloads


The RF Decoders, Tools Suite & Export Tool are bundled into one easy to use release.

[Download Here](https://github.com/oyvindln/vhs-decode/releases/)

[Read The Readme For Basic Use](https://github.com/oyvindln/vhs-decode#readme)


## Dependencies


[Microsoft Visual C++ 2022 Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe) to be installed (Often already installed by other apps)

&

[GNU Radio Companion](https://wiki.gnuradio.org/index.php/InstallingGR)


# Quality of Life Improvements 


Setting `.tbc` files to always open with ld-analyse via `right click --> open with` then at the bottom `look for anouther app on this PC` then after browsing to `ld-analyse.exe` in your decode or ld-tools folder `always use this app to open .tbc files` and your done!

Dark mode for ld-analyse can be run with `ld-analyse -style fusion` via CMD, or you can modify a shortcut for it.


## Usage


[Windows Terminal](https://apps.microsoft.com/detail/windows-terminal/9N0DX20HK701?hl=en-gb&gl=US) is the quickest way, to have it always open as CMD go into `settings --> default profile --> command prompt.` then right click and `open in terminal` inside the decode directory.

You can also use `CMD` Command Prompt / `Powershell` directly and just `cd` to the directory.

Once your inside `decode` folder and run `decode.exe` followed by a space with the `vhs` / `ld` / `cvbs` / `hifi` for the respective decoders.

Example:

    decode.exe vhs --frequency 16 --system pal family-cut-16msps-8bit.flac Windows-Test-Decode-2023

**NOTE**

Commands are all the same as Linux all normal docs apply for usage and handling.


## Exporting Video

To make a basic export simply run the export tool inside the folder via CMD or drag and drop.

    tbc-video-export.exe Input.tbc

This will make a FFV1 10-bit 4:2:2 .mkv file for any CVBS or S-Video type TBC file set please read the [Standard Export Guide](TBC-to-Video-Export-Guide) for useage on profiles for more codec options and audio muxing.


## Compressing FM RF Captures


There is `ld-compress.bat`, `ld-compress-nvidia-gpu.bat`, `s16-to-flac.bat`

The first 2 scripts take DomesDay Duplicator 40msps 10-bit packed captures to 16-bit FLAC compressed files from 2.8GB to 625MB per min +- a few MB basically `.lds` to `.ldf` in simple terms.

**NOTE:** These scripts only work with your `.lds` files inside the decode folder unless ld-lds-converter/FFmpeg path is fully defined, making it no longer portable.

There is also [Compression Scripts for CX Card captures](https://github.com/happycube/cxadc-linux3/tree/master/CXADC-Compression-Scripts/Windows)


## Issues & Level of Support


Windows builds are fully working to decode FM and CVBS video, hifi audio, process EFM data from laserdiscs, extract VBI data with `ld-process-vbi` inspect tbc files with `ld-analyse` and even playback the TBC files with the [FL2K USB 3.0 adapters](TBC-to-Analogue) is possible.

RTLSDR Decode is also fully supported with GNU-Radio installed. 

Note: 26.01.2024 the current build does not have hifi-decode fully updated for universal flac input but will be on the next build 

The DomesDay Duplicator can have sample drop issues on Windows, this has not been observed on MacOS or Linux builds however.

### ld-decode (LaserDiscs)


- [x] Capture (Via DdD)
- [x] Decoding
- [x] Video Export

**NOTE** RF capture is standardised around the DomesDayDuplicator (DdD) and its windows app all core tools required is fully working.

**NOTE** Some users might have slight RF drop issues on some builds of windows with the DdD.

### cvbs-decode (Composite Video)


- [x] Capture (CXADC - Linux USB Live Install)
- [x] Decoding
- [x] Video Export

Same as ld-decode in terms of one signal to one TBC file, however capture is only standardised with the CX Cards so SDR/ADC units with 28msps+ need to be vetted for windows side capture, but capture can be done today via Linux Live install.

**Note!** DomesDayDuplicator (Rev 3) does not work for CVBS capture.


### vhs-decode (Tape Media)


- [x] Capture (Via DdD)
- [x] Decoding
- [x] Video Export


`ld-chroma-decoder.exe` / [FFmpeg Command](https://github.com/oyvindln/vhs-decode/wiki/Command-List#ffmpeg-quick-export-luma-bw-ffv1-mkv) can export B/W Luma full-frame or active area directly.

Composite formats like SMPTE 1" Type C are 1 TBC file however.


### hifi-decode


Note there is [RTLSDR Decode](RTLSDR) & [HiFi-Decode](HiFi-Decode)

- [x] Capture (DdD/RTL-SDR)
- [x] Decoding to Audio (GNURadio/WSL2)

HiFi-Decode is intergrated into the windows build now but not fully tweaked yet.

Capture can be done with GNURadio/RTLSDR and hifi-decode can be used in WSL2, or you can install dependencys manually if the current build is not working.

## Install FFmpeg/SoX/FLAC inside windows


These commands will install these in `PATH` so the tools are available system-wide.

Open a PowerShell Terminal as administrator.

Install Choco (chocolatey package manager) 

    Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

Then you can install the following system-wide without any hassle.

Install FFmpeg

    choco install ffmpeg

Install FLAC

    choco install flac

Install SoX (Manual Currently)

[SoX 14.4.2 Download](https://sourceforge.net/projects/sox/files/sox/14.4.2/)