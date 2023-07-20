


## MacOS Build 

pepie34 - https://discord.com/channels/665557267189334046/676084498097766451/1093464801029668954

## Install Package Managers 


[Anaconda](https://docs.anaconda.com/anaconda/install/mac-os/)

[Brew](https://brew.sh/)


## Install Dependiencys

    brew install pv 

--------

    conda create --name vhs-decode

--------

    conda activate vhs-decode

--------

    conda install clang git fftw ffmpeg openssl make cmake setuptools numpy scipy matplotlib tk numba  cython libclang libclang-cpp qwt qt-main

--------

    export SDKROOT=`xcrun --sdk macosx --show-sdk-path`

## Install VHS-Decode

`git clone https://github.com/oyvindln/vhs-decode.git vhs-decode`

`cd vhs-decode`

# IMPORTANT change the first line of setup.py from /usr/bin/python3 to /usr/bin/env python3

`python ./setup.py install`

`mkdir build2
cd build2
cmake .. -DCMAKE_BUILD_TYPE=Release -DUSE_QT_VERSION=5
make -j4`