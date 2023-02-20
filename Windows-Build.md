# Windows Native Builds 

## Downloads

The RF Decoders [Download Here](https://github.com/oyvindln/vhs-decode/releases/tag/vhsdecode_0.1)

The ld-tools suite [Download Here](https://github.com/oyvindln/vhs-decode/releases/tag/tools_prerelease_7)

## Dependencys

[Microsoft Visual C++ 2022 Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe) to be installed (Often already installed by other apps)

&

[GNU Radio Companion](https://wiki.gnuradio.org/index.php/InstallingGR)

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

Install SoX

    choco install sox.portable

## Usage

Ideally, you should use windows terminal (and have it open as CMD settings-->defauly profile-->Command prompt)

Then you can open the `decode` folder and run `decode.exe` followed by a space with the `vhs` / `ld` / `cvbs` for the respective decoders.

    Options are vhs, ld, cvbs

Example:

    C:\Users\harry\Desktop\decode>decode.exe vhs -f 16 -p family-cut-16msps-8bit.vhs Windows-Test-Decode-2023

**NOTE**

**Commands are all the same as Linux all normal docs apply for usage and handling**

## Issues

This is in the alpha phase but fully working to actually `decode` and view the data.

### ld-decode 

Is fully working! with the DdD and RF capture. (if sticking to resources provided within the projects)

### cvbs-decode

Is fully working! (ish), will require an SDR or Linux Live install to get captures of FM RF data as there is no CXADC driver for windows. (yet)

### vhs-decode

Its Decoding! But sadly due to the requirement of the `gen_chroma_vid.sh` script to combine the two chroma and luma TBC files you can capture and decode compress and uncompress data 100% windows side but you cant make colour video files without using the script inside a [WSL2](WSL2-Setup) or full Linux install, as the `ld-chroma-decoder.exe` will only read one file input currently and make a mono or B/W video so if you dont need colour video files it works just fine. (The scripting issue will be addressed in future updates) 

### hifi-decode

Is not ported to the windows build currently, however decoding and capture can be done fully windows side with GNU Radio or WSL2 is always there.
