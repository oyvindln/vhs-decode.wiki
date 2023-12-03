# MacOS 

vhs-decode / ld-decode on MacOS (ARM)

<img src="assets/ld-analyse-rev7/ld-analyse_MacOS_Apple_M2.png"  width="1000" height="">

## The DomesDayDuplicator build for MacOS (Arm) can be found [here](https://github.com/harrypm/DomesdayDuplicator#macos-software-installation)

<img src="assets/images/Hardware/DdD_MacOS_2023-07-15_at_9.09.46_PM.png" width="" height="">


# Building The Decoders (needs verification/testing)

Requirements: 

[Brew](https://docs.brew.sh/Installation) Is needed to pull down the correct packages.

Install Dependencies (note - python 3.11 is needed as numba does not support python 3.12 yet):

    brew install qt@5 qwt-qt5 ffmpeg python@3.11

## MacOS (ARM)

2: 

Download Decode-Suit

    git clone https://github.com/oyvindln/vhs-decode.git vhs-decode
    cd vhs-decode

Once cloned from git, run this to install the python part:

    pip3 install .


Then build ld-tools suite:

    mkdir build
    cd build

    cmake .. -DCMAKE_BUILD_TYPE=Release -DUSE_QT_VERSION=5 -DQT_DIR=/opt/homebrew/opt/qt@5/lib/cmake/Qt5 -DQt5_DIR=/opt/homebrew/opt/qt@5/lib/cmake/Qt5 -DQWT_INCLUDE_DIR=/opt/homebrew/opt/qwt-qt5/lib/qwt.framework/Headers -DQWT_LIBRARY=/opt/homebrew/opt/qwt-qt5/lib/qwt.framework

    make -j8

(assuming this is on ARM macOS, iirc x86 macOS has homebrew in a different place)

    sudo make install 

This should install the binaries in your bin folder, otherwise you can run them from the vhs-decode folder.


## Notes  


[DD86 Discord](https://discord.com/channels/665557267189334046/676084498097766451/1126341637962997892)