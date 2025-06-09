# MacOS Builds 


Previous Page [Home](home)

Next Page [Hardware Installation Guide](Hardware-Installation-Guide)


<img src="assets/ld-analyse-rev7/ld-analyse_MacOS_Apple_M2.png" width="" height="">


# Download & Usage


Self-Contained builds are published on the releases page: [MacOS (Intel & Arm)](https://github.com/oyvindln/vhs-decode/releases)

> [!CAUTION]
> Due to developers not physically owning a range of Apple x86 and Arm systems, this is entirely tested by community members, and virtual environments, binaries may be broken, but we will try to maintain manual building until this situation changes.


We have support for Apple Silicone (ARM) and Apple Intel (x86) systems.
 
Open a terminal after moving the apps to your applications directory.

Run `decode.app` with `vhs`, `ld`, `cvbs`, `hifi` at the start i.g `decode.app vhs` calls the decoder you desire, commands are universal.

Run `tbc-tools.app` opening it will call ld-analyse, otherwise manually call tools via `tbc-tools.app ld-chroma-decoder`.


## DomesDay Duplicator (DdD)


<img src="assets/images/Hardware/DdD_MacOS_2023-07-15_at_9.09.46_PM.png" width="400" height="">


Builds for MacOS (Arm) can be found [here](https://github.com/harrypm/DomesdayDuplicator/wiki/Software-Setup-User-Guide#installing-the-software).


# Manually Building


MacOS x86 & Arm is supported.

> [!WARNING]
> Only MacOS 11 "Big Sur" and newer is supported with native building and self-contained binaries. 

> [!NOTE]
> Brew is required to pull down the correct packages.

> [!TIP]
> If your having installation problems or want automated installation assistance, use Agent mode with [Warp terminal](https://app.warp.dev/referral/WDW45K), If it manages to solve an installation issue please make an issue ticket, and post your entire start to finish process dialogue on the terminal so documentation can be updated.


Install [Brew](https://docs.brew.sh/Installation):

Open a Terminal and paste:

    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

Install Dependencies:

    brew install cmake pkg-config qt qwt ffmpeg fftw python pipx rust

Download vhs-decode repository

    git clone https://github.com/oyvindln/vhs-decode.git vhs-decode
    cd vhs-decode

Once cloned from git, run this to install the python part:

    pipx ensurepath
    pipx install . --python python3.12

Install TBC-Video-Export

    pipx install tbc-video-export

(There is also [self contained builds](https://github.com/JuniorIsAJitterbug/tbc-video-export/releases) if install issues arise)

Then build ld-tools suite:

    cmake -B build -DCMAKE_BUILD_TYPE=Release -DUSE_QT_VERSION=6 -DBUILD_PYTHON=false
    cmake --build build -j8
    cmake --install build 

This should install the binaries in your bin folder, otherwise you can run them from the vhs-decode folder.

## Notes  


[DD86 Discord](https://discord.com/channels/665557267189334046/676084498097766451/1126341637962997892)


# Page End 


Previous Page [Home](home)

Next Page [Hardware Installation Guide](Hardware-Installation-Guide)
