# Windows Native Builds 


Previous Page [Home](home)

Next Page [Workflow Guide](Workflow-Guide)


<img src="assets/images/vhs-decode-gui/Decode_Launcher_Windows_2026_03_13.png" width="600" height="">

> Decode Launcher Universal GUI - 2026


<img src="assets/tbc-tools/v3.x.x/Diamler_Chrysler_NTSC_SP_tbc-analyse_current_windows.png" width="600" height="">

> TBC-Tools tbc-analyse 2026 with Diamler Chrysler NTSC SP demo tape.


## YouTube Video


Basic rundown of how to use the workflow in 6 minutes:

[YouTube](https://www.youtube.com/watch?v=Xb128g617sg) / [Odysee](https://odysee.com/@vhs-decode:7/vhs-decode-basic-overview-2024:b)

<a href="http://www.youtube.com/watch?feature=player_embedded&v=Xb128g617sg" target="_blank">
 <img src="assets/images/video-thumbnails/decode-basic-video-thumbnail-1-2024.png" alt="Watch the video" width="300" height="" border="" />
</a>


> [!TIP]
> You can real-world run this exact example in the video with [The Munday Demo Tape](https://archive.org/details/vhs-decode-munday-demo-tape-2022) from the Internet Archive! 


## Downloads


The RF Decoders & TBC-Tools suite use self-contained portable binary releases.

- [VHS-Decode Releases](https://github.com/oyvindln/vhs-decode/releases/)
- [TBC-Tools Releases](https://github.com/harrypm/tbc-tools/releases)

There is also alternative decoders with Rust and Dotnet ports which lag behind in features but are vastly faster on modern hardware.

- [Tape Decode Rust](https://github.com/harrypm/tape-decode-rust)
- [Decode Dot Net](https://github.com/JunliangRen/vhs-decode-dotnet)


## Dependencies


- [Microsoft Visual C++ 2022 Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe) to be installed (Often already installed by other apps)

- [GNU Radio Companion](https://wiki.gnuradio.org/index.php/InstallingGR)


# CLI Use


1. Download the `decode_v0.4.0_windows.zip` & `tbc-tools_v3.x.x_windows.zip` (x86 or arm64) package for your OS, extract all files to a folder called `decode`. 

2. Place this on your desktop or a drive that your working with your FM RF files on as all the tools and scripts inside are self contained so they can be placed in and run from any location as long as they are all together in one folder.

3. You can use `CMD` (Command line) or `PowerShell` but if your a Windows 10 or 11 users then you can use [Windows Terminal](https://apps.microsoft.com/detail/windows-terminal/9N0DX20HK701?hl=en-gb&gl=US) which is much nicer or if you want AI/LLM assistance [Warp Terminal](https://app.warp.dev/referral/WDW45K).

4. With your Terminal open inside the `decode` folder enter `decode.exe` followed by a space with `vhs` / `ld` / `cvbs` / `hifi` to call the respective decoder you wish to use, you can run decode independently and with as many instances as you wish in separate tabs or windows.

> [!TIP]  
> To have Terminal always open as CMD go into `settings --> default profile --> command prompt` then you can now right click and `open in terminal` inside a folder directory or any outer directory you wish to use the command line in. 


# Usage


- [The README For Basic Use](https://github.com/oyvindln/vhs-decode#readme)
- [The Full Command list](Command-List) breaks down every decoders full command options.
- [RF Capture Decoding Guide](RF-Capture-Decoding-Guide) breaks down basic full use of all the decoders. 

To decode media you need to do 3 things 

- Call a decoder `vhs` / `ld` / `cvbs` / `hifi`
- State input file & output file names 
- State the frequency of the RF data
- State the [TV System](TV-Systems) 

Example Command:

    decode.exe vhs --threads 4 --frequency 40 --system pal Munday_Demo_Tape_Video_RF_DdD_40msps_16-bit.ldf Decoded_Tape_Filename

> [!TIP]
> You change filename to whatever your tape name is. 

You will have the following files from the decoder:

`filename.tbc`        - Luminance (Y) Image Data (Combined Y/C for CVBS)

`filename_chroma.tbc` - Chrominance (C) Image Data (QAM Modulated)

`filename.tbc.json`   - Frame Descriptor Table (Resolution/Dropouts/SNR/Frames/VBI Timecode)

`filename.log`        - Timecode Indexed Action/Output Log


To make a basic video file export simply use the export tab inside tbc-analyse after adjusting your framing with the RED border lines.

Manually you can easily use tbc-video-export directly if you wanted. 

    tbc-video-export.exe filename.tbc Munday_Demo_Tape_Video_FFV1

This will make a FFV1 10-bit 4:2:2 `filename.mkv` file for any CVBS or S-Video type TBC file set.

Please read the [Video Export Guide](TBC-to-Video-Export-Guide) for full usage on export profiles for adjusting framing options, codecs & audio muxing.


# Quality of Life Improvements 


<details closed>

<summary>TBC-Analyse Always Open TBC</summary>
<br>

On a `.tbc` file simply `right click --> open with` then at the bottom `look for anouther app on this PC` then after browsing to `tbc-analyse.exe` in your decode folder `always use this app to open .tbc files` and your done!

</details>


## Compressing FM RF Captures


Today all post capture compression and resampling has moved to the cross-platform [FLAC-Chop](https://github.com/harrypm/FLAC-Chop/releases)

If you encounter uncompressed data or legacy 10-bit packed `.lds` or wish to "chop" parts or start/ends of captures then this is the AIO tool for that task all modern captures should be made via [MISRC GUI](https://github.com/harrypm/MISRC-GUI) directly to FLAC and appropriate sample rates for the format being ingested. 

<img src="assets/images/graphics/FLAC-Chop-Current.png" width="500" height="">


## Issues & Level of Support


Windows builds are fully working for ld-decode, vhs-decode, cvbs-decode, hifi-decode. Alongside tbc-tools.

The workflow is the same as the native Linux experience with standard RAW or FLAC compressed RF data files, tbc file reading viewing and metadata exporting, and encoding and export to video files is a fluid "copy-paste" experience today for basic use.

Analogue playback (CVBS/S-Video) for TBC files is also somewhat supported via [FL2K USB 3.0 adapters](TBC-to-Analogue) as the software also is built for Windows.

CVBS & S-Video RAW capture can be provided via the [MISRC](https://www.misrc.org).

> [!WARNING]  
> The DomesDay Duplicator older app versions, can have sample drop issues on Windows, this has not been observed on MacOS or Linux builds however, please ensure your using the latest build.

> [!NOTE]  
> The DomesDayDuplicator (Rev 3) does not work for CVBS capture.

> [!NOTE]  
> The use of Linux via Live USB or dedicated secondary installation on a SSD is recommended for capture however decoding/compressing/export can be done all windows side without issue today.


# Manually Building on Windows (legacy)


To build for contribution or testing builds should run though an GitHub actions workflow file, this replicates a real-world release, there is a nightly release profile for making easy quick test releases on your forks for sharing and development. 


<details closed>

<summary>How to Install FFmpeg/SoX/FLAC Globally for Windows (legacy) </summary>
<br>

If you don't already have these installed globally the commands will install these in `PATH` so the tools are available system-wide.

Open a PowerShell Terminal as administrator.

Install Choco (chocolatey package manager) 

    Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

Then you can install the following system-wide without any hassle.

Install FFmpeg

    choco install ffmpeg

Install FLAC

    choco install flac

Install [SoX 14.4.2](https://sourceforge.net/projects/sox/files/sox/14.4.2/) manually. 


</details>

<details closed>

<summary>Manual Install Docs</summary>
<br>

Install Python then run inside a Windows terminal:

## Install via pypy package

    py -m pip install vhs-decode[hifi-gui]


https://github.com/oyvindln/vhs-decode/assets/56382624/f9a90f5b-7a32-48bb-b79c-0deceb8e49e4


<img src="assets/images/software-building/explorer_native_build_windows_10.png" width="500" height="">


###  Python parts (vhs-decode/ld-decode/cvbs-decode/hifi-decode)


## Installing dependencies


Install Git:
https://gitforwindows.org/

Install rust:
https://rust-lang.org/

Install Python for windows :
https://www.python.org/downloads/windows/
(Note that due to the numba dependency which takes some time to support new major python releases you can not always use the latest major release, check the numba [issue tracker](https://github.com/numba/numba/issues) for whether the latest release is supported by numba yet.)

Install the version of Microsoft Visual Studio that corresponds to the version of python (using the wrong version will cause linker failures when building cython modules.) For Python 3.13 and 14 that is Visual Studio 22.x meaning the latest release will work.

> [!NOTE]  
>Not needed now but noted here as they can be installed as part of MSVC

CMake (Can be installed bundled as part of recent versions of MSVC):
https://cmake.org/

vcpkg (Can be installed bundled as part of recent versions of MSVC):
https://vcpkg.io/en/


#### Downloading source and building


Launch the git gui, chose ```https://github.com/oyvindln/vhs-decode.git``` as source and your preferred location to store the source code on your system as destination (note the source will be stored in the root of this folder) and click clone.

From the start menu, launch "x64 Native Tools Command prompt for VS 2022" (If you have multiple versions of Visual studio installed make sure you are launching the one from the tools you just installed) This will launch a command prompt.

Navigate to a folder to use as a working folder using the ```cd``` command (e.g ```cd d:\programming\```).

Run ```py -m venv decode``` to create a virtual python environment to use, then run ```decode\Scripts\activate``` to activate it.

Now, navigate to the source folder you checked out earlier with ```cd```. Once there, run ```py -m pip install .[hifi_gui]```. This should build and install vhs-decode into the virtual environment. 

You only have to use the MSVC tools command prompt when building the package, otherwise you can simply open a normal powershell session and activate the python virtual environment with ```path\to\virtual\environment\Scripts\activate``` to be able to run vhs-decode/ld-decode etc as the MSVC tools promt is only needed for the C compiler for compiling the cython modules.


#### Building rust and cython modules in-place


- For running the tools from the source directory and/or making pyinstaller packages

From the MSVC tools command prompt, with the virtual environment activated either go through the normal install, or run cd to the source directory and run ```pip install -r /requirements.txt``` and ```pip install setuptools cython``` to install the needed dependencies. Optionally also run ```pip install pyqt5``` if you want to be able to use the gui part of hifi-decode. Then run
```$env:SETUPTOOLS_RUST_CARGO_PROFILE= = 'Release'; py setup.py develop``` in the source directory.


### Building Tools


Install needed tools:

MS Visual Studio (Only C++):
https://visualstudio.microsoft.com/

CMake (Can be installed bundled as part of recent versions of MSVC):
https://cmake.org/

vcpkg (Can be installed bundled as part of recent versions of MSVC):
https://vcpkg.io/en/

Navigate to the vhs-decode source folder and open a powershell session.

Replace the paths in the command in the next line with corrects paths for your system
If you installed vcpkg via visual studio the first one is likely correct if you used the default install location, if not you have to modify it. If you did not install vcpkg via visual studio there may be some extra steps to set it up.

The second path has to be a short one used as a temporary folder, it is due to a bug that may or may not still be present and may or may not still be needed, see
https://github.com/microsoft/vcpkg/issues/30446


`cmake -B build -S . -DBUILD_PYTHON=OFF -DCMAKE_TOOLCHAIN_FILE="c:/Program Files/Microsoft Visual Studio/2022/Community/VC/vcpkg/scripts/buildsystems/vcpkg.cmake" -DVCPKG_INSTALL_OPTIONS="--x-buildtrees-root=D:\vcpkg_vs"`

Now run the command, if the paths were set up correctly, this will set up cmake and start downloading and building dependencies via vcpkg - this will take a very long time (many hours or even more on a slow system) as it involves buiding parts of Qt.

Once finished, navigate into the build directory with ```cd build``` and run:
```msbuild /nologo -m .\ld-decode-tools.sln /property:Configuration=Release``` to compile the tools themselves.

MSVC will put some, but not all the needed .dll files together with the tools into the sub-directories where the .exe files end up, so you will have to manually copy some dll files and .dll plugins over from the 

`<vhs-decode-source>/build/vcpkg_installed/x64-windows/bin>` directory to get them to run. 

Qt Plugins will be under the `<vhs-decode-source>/build/vcpkg_installed/x64-windows/Qt6>` directory.

There may be some ways to automate this in the future.

</details>


# Page End