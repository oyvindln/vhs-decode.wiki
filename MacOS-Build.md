# MacOS Builds 


Previous Page [Home](home)

Next Page [Workflow Guide](Workflow-Guide)

<img src="assets/images/vhs-decode-gui/Decode_Launcher_MacOS_2026_03_13.png" width="600" height="">

> Decode Launcher Universal GUI - 2026


# Download & Usage


Self-Contained `.app` builds are available, but will require admin user permissions for first launch. 

- [Decode for MacOS x86 Intel & Arm](https://github.com/oyvindln/vhs-decode/releases)
- [TBC Tools for MacOS x86 Intel & Arm](https://github.com/harrypm/tbc-tools/releases)

We target MacOS 15 for builds and support.


## Allow MacOS to install non-signed apps 


Open a Terminal or use [Warp Terminal](https://app.warp.dev/referral/WDW45K).

1. Open System Settings: Click on the Apple menu in the top-left corner of your screen and select “System Settings.”

2. Navigate to Privacy & Security: In the sidebar, click on “Privacy & Security.”

3. Keep System Settings Open: Ensure this window remains open throughout the process.

Open Terminal: Go to Applications > Utilities > Terminal.

Disable Gatekeeper: In the Terminal window, paste the following command and press Enter:

     sudo spctl --master-disable 

You will be prompted for a password, to run the command, this unlocks the "allow any" option for apps. 

1. Then open System Settings --> Privacy & Security
2. At the bottom under "security" there will be a prompt to allow application from Anyware to run.
3. Click allow when prompted after the first launch of the new `tbc-tools.app` or `vhs-decode.app`

<img src="assets/images/vhs-decode-gui/Decode_MacOS_Persmisisons.png" width="300" height="">


## Use Decode & Tools via CLI


Open a terminal after moving the apps to your applications directory.
Run `vhs-decode.app` with `vhs`, `ld`, `cvbs`, `hifi` at the start i.g `decode.app vhs` calls the decoder you desire, commands are universal.

Run `tbc-tools.app` opening it will call ld-analyse, otherwise manually call tools via `tbc-tools.app ld-chroma-decoder` for example.


# Manually Building


MacOS x86 & Arm is supported.

> [!WARNING]
> Only MacOS 11 "Big Sur" and newer is supported with native building and self-contained binaries. 

> [!NOTE]
> Brew is required to pull down the correct packages.

> [!NOTE]
> As one of the dependencies (numba) takes some time to support the latest major python release, once a new major release of python is out you will have to use a previous version until numba is updated to support the latest version. See the [numba github repository](https://github.com/numba/numba) for details on whether the latest version of python is supported or not. As of may 2026 that is python 3.14 which is supported.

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
    pipx install .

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

### DomesDay Duplicator (DdD)


<img src="assets/images/Hardware/DdD_MacOS_2023-07-15_at_9.09.46_PM.png" width="400" height="">


Builds for MacOS (Arm) can be found [here](https://github.com/harrypm/DomesdayDuplicator/wiki/Software-Setup-User-Guide#installing-the-software).



# Page End 


Previous Page [Home](home)

Next Page [Hardware Installation Guide](Hardware-Installation-Guide)
