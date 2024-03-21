# Notes

This setup is for Windows 10/11.

Currently there is no native windows exe releases.

# Download VHS-Decode & HiFi Decode

Directly download the .zip files

# Windows Setup Install

First go to https://visualstudio.microsoft.com/downloads/

01. Download Visual Studio 20xx - Community Edition

02. Once downloaded you want to install, Desktop development with C++.

04. Restart Your Computer.

## Tools for aquiring tools 

Install [Chocolaty](https://chocolatey.org/install)

Install [QT](https://www.qt.io/download-qt-installer?hsCtaTracking=99d9dd4f-5681-48d2-b096-470725510d34%7C074ddad0-fdef-4e53-8aa8-5e8a876d6ab4) (This has Cygwin)

Install [Git](https://git-scm.com/download/win)

Install [Python](https://www.python.org/downloads/)

[Bundle Download]()

# Downloading Dependencies

In windows the only way to get most of the dependencies is the winget package manager (Included by stock)

Open a Windows Power Shell or CMD Terminal (as administrator)

Install Choco (chocolatey package manager)

    Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

To look for packages [click this link](https://community.chocolatey.org/packages?)

Then you can install these tools system wide (PATH) without any hassle. 

Install FFmpeg

    choco install ffmpeg 

Install FLAC 

    choco install flac

Install SoX 

    choco install sox.portable

Install Python 3 (Pip/Pip3)

    choco install python3

Install Make 

    choco install make

Install Cmake

    choco install cmake

Install Python 3

    choco install python3

Install pip

    choco install pip

Install Cython

    pip install cython


Install Python 3 Numpy

    choco install numpy


# gen_chroma_vid Windows

Windows Tools with Modified Scripts [Download]()

Install [Cygwin](https://www.cygwin.com/)

Open Cygwin terminal and enter your directory

    cd C:/Users/harry/Desktop/vhs_decode

Run the script just like on Linux with

    python3 tbc-video-export.py

    