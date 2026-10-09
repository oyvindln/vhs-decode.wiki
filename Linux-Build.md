# Linux Installation 


Previous Page [Home](home)

Next Page [Workflow Guide](Workflow-Guide)


<img src="assets/images/vhs-decode-gui/Decode_Launcher_Linux_2026-03-13.png" width="600" height="">

> Decode Launcher Universal GUI - 2026

<img src="assets/tbc-tools/v3.x.x/Diamler_Chrysler_NTSC_SP_tbc-analyse_current_linux.png" width="600" height="">

> TBC-Tools tbc-analyse 2026 with Diamler Chrysler NTSC SP demo tape.

## Downloads


Self Contained `.AppImage` binaries

- [Decode Linux x86 & ARM64](https://github.com/oyvindln/vhs-decode/releases/)
- [TBC-Tools Linux x86 & ARM64](https://github.com/harrypm/tbc-tools/releases/)

There is also alternative decoders with Rust and Dotnet ports which lag behind in features but are vastly faster on modern hardware.

- [Tape Decode Rust](https://github.com/harrypm/tape-decode-rust)
- [Decode Dot Net](https://github.com/JunliangRen/vhs-decode-dotnet)

> [!NOTE]
> AppImage files need read/write and self execution permissions.

To give the AppImage's permissions open terminal in the directory and use:

    chmod +x decode.AppImage tbc-tools.AppImage 


> If the files are not named the above just rename them before running the command, all 3 binary packages should be in the same decode folder. 

[Linux Compatibility Doc - May be outdated](https://docs.google.com/document/d/132ycIMMNvdKvrNZSzbckXVEPQVLTnH_YX0Oh3lqtkkQ)



## Binary Usage 


Decode launcher will open by default, if no CLI interaction is given. 

Open a terminal and use the following commands :

Workflow assumes you have the decoder/tools/export in the same folder and at least FFmpeg installed systemwide this normally should be under `User/Home/decode`.

Run `./decode.AppImage` with `vhs`, `ld`, `cvbs`, `hifi` at the start.

Example: `./decode.AppImage vhs` calls vhs-decode, commands are universal.

Run `./tbc-tools.AppImage` like any normal GUI app to open tbc-analyse, the `ld-xxxx` tools are used just like Linux via CLI but within the decode folder.


## Compressing FM RF Captures


Today all post capture compression and resampling has moved to the cross-platform [FLAC-Chop](https://github.com/harrypm/FLAC-Chop/releases)

If you encounter uncompressed data or legacy 10-bit packed `.lds` or wish to "chop" parts or start/ends of captures then this is the AIO tool for that task all modern captures should be made via [MISRC GUI](https://github.com/harrypm/MISRC-GUI) directly to FLAC and appropriate sample rates for the format being ingested. 

<img src="assets/images/graphics/FLAC-Chop-Current.png" width="500" height="">



## Manual Building (legacy)


<details closed>

<summary>Manual Install Docs</summary>
<br>


To build for contribution or testing builds should run though an GitHub actions workflow file, this replicates a real-world release, there is a nightly release profile for making easy quick test releases on your forks for sharing and development. 


This is the workflow to manually build the decoders and toolchain.

The vhs-decode repository also has [hifi-decode](hifi-decode), [cvbs-decode](cvbs-decode) & [ld-decode](https://github.com/happycube/ld-decode) included.

As of 2026 this is more aimed at users who which to develop and tinker with decode vs use in a fixed production way as that should be based around the bianry releases.


## Install all dependencies


> [!TIP]
> If your having installation problems or want automated installation assistance, use Agent mode with [Warp terminal](https://app.warp.dev/referral/WDW45K), If it manages to solve an installation issue please make an issue ticket, and post your entire start to finish process dialogue on the terminal so documentation can be updated.

Install all dependencies required by LD-Decode and VHS-Decode:

    sudo apt install curl git qtbase5-dev libqwt-qt5-dev libfftw3-dev libavformat-dev libavcodec-dev libavutil-dev ffmpeg pv pkg-config make cmake sox pipx g++ python3-dev python3-pip


Install vhs-decode repository:

Download decode suite:

    git clone https://github.com/oyvindln/vhs-decode.git vhs-decode

Enter into decode directory :

    cd vhs-decode

Install [Rust Compiler](https://www.rust-lang.org/tools/install) (required for decode v0.3.5 onwards)

    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y

Verify Rust Compiler 

    source "$HOME/.cargo/env" && echo "Rust version: $(rustc --version)" && echo "Cargo version: $(cargo --version)"

Ubuntu 22.04/Linux Mint 21/Debian may also need this library installed if one wants to use the GUI version of hifi-decode:

    sudo apt install libxcb-cursor0

For Arch Linux

    pacman -S base-devel git qt5-base qwt fftw ffmpeg pv cmake sox python python-pipx


> [!NOTE]
> NixOS Linux has pre-made [nur-packages](https://github.com/JuniorIsAJitterbug/nur-packages) for vhs-decode, cxadc and outer tools within the projects.

Set up pipx

    pipx ensurepath

Install TBC-Video-Export

    pipx install tbc-video-export

(There is also [self-contained builds](https://github.com/JuniorIsAJitterbug/tbc-video-export/releases) if install issues arise)

Optional dependencies for GPU (Nvidia Cards) FLAC compression support:

    sudo apt install make ocl-icd-opencl-dev mono-runtime

Also Requires FlaLDF [Download & Install via .deb for Linux](https://github.com/TokugawaHeavyIndustries/FlaLDF/releases/tag/v0.1b)


> [!NOTE]
> Debian/ubuntu does not have a qt6 version of qwt in repositories as of yet so you have to inform the build script to use Qt5 if both qt5 and qt6 are installed with `-DUSE_QT_VERSION=5` as it might otherwise try to compile with qt6 instead and failing to locate qwt. The option is otherwise not needed.

> [!NOTE]
> HiFi-Decode preview function - the python library sounddevice requires portaudio (libportaudio2 on ubuntu) this is not included in the self-contained binaries and has to be installed locally if not already installed. (included with most desktop environments)


## Build VHS-Decode & Legacy LD-Tools Suite


The vhs-decode repository also has hifi-decode, cvbs-decode, ld-decode included.

Build and install vhs-decode via pipx, using **one** of the below scripts.

### Base installation

    pipx install .

### With hifi-decode gui

    pipx install .[hifi_gui_qt6]

### With Intel specific cpu optimisations

    pipx install .[intel]

### If updating or reinstalling, you may need to add the `--force` flag to overwrite/update the previous installation.

    pipx install .[intel,hifi_gui_qt6] --force


## Tools


You may wish to use the updated [tbc-tools](https://github.com/harrypm/tbc-tools/) over the legacy ld-tools which have ceased upstream dev work in favor for [decode-orc](https://github.com/simoninns/decode-orc) as it is no longer under the main source repos.

There are [binary releases](https://github.com/harrypm/tbc-tools/releases) which is the preferred way going forward for post-decode tooling.

## How to Update


To update your local repository enter `git pull` into the terminal while inside the vhs-decode directory, and then do `pipx install .[hifi_gui_qt6] --force` it will overwrite your previous installation and deploy the current version of the decoders.

To update the tools to the latest version, the steps under "Compile and Install ld-tools suite: (Required)" has to be re-ran after a `git pull`. The tools are not updated very often.

> [!NOTE]  
> debian/ubuntu does not have a qt6 version of qwt in repositories as of yet, so you have to inform the build script to use Qt5 if both qt5 and qt6 are installed with `-DUSE_QT_VERSION=5` as it might otherwise try to compile with qt6 instead and failing to locate qwt. The option is otherwise not needed.


Go back to the main directory with 

    cd .. 


## Updating


To update the decoders and tools do `git pull` while inside the vhs-decode directory, and repeat the above build & compile steps. 

> [!WARNING]
> You may have to add `--force` when git pull updating i.g `pipx install .[hifi_gui_qt6] --force`

Binary versions, there is no automatic updates simply check back on the [releases](https://github.com/oyvindln/vhs-decode/releases) page from time to time.


## Legacy Building


Older builds may have use for testing or understanding, deprecated or older revisions of functions.

Between 2021-2024 there was 2 notable turning points in the building process.

Pre-Pipx switchover

Pre-Cmake switchover


## Manually Building Binaries


To have standalone files which can be run without any Python on a destination system the following steps have to be taken.

first install pyinstaller

    pip install pyinstaller

Within the vhs-decode directory:

Before pyinstaller can be used we have to compile the Cython based part of the project run

    python setup.py build_ext --inplace

After that there should be new modules in the vhsdecode subdirectory, for Python3.11 it should look like this

- `hilbert.cpython-311-x86_64-linux-gnu.so`
- `linear_filter.cpython-311-x86_64-linux-gnu.so`
- `sync.cpython-311-x86_64-linux-gnu.so`

Create binary for vhs-decode by using pyinstaller

`pyinstaller vhs-decode`

(or if you want it in one file: `pyinstaller --onefile vhs-decode`)

Create binary for hifi-decode by using pyinstaller

`pyinstaller hifi-decode`

(or if you want it in one file: `pyinstaller --onefile hifi-decode`)

Pyinstaller is platform dependent. So compiling on a Windows machine will only give Windows executables. Compiling on Linux only give Linux x86 executable, same applies to Apple X86 and Apple ARM.


</details>


# Page End


Previous Page [Home](Home)