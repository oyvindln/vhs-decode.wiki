Tested on Ubuntu 20.04 LTS, On Windows 10.

YouTube video: https://youtu.be/IL7Jd9rjgrM

While this is mostly copy-paste, this is still a very borky thing.

## WSL2 PowerShell Enable & Setting Command:

    dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
    dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
    wsl --set-default-version 2

## WSL2 VHS-Decode install

**Run through the readme install commands as normal** if any issues pop up run through this install command list until errors no longer occur.

---------------------------------

    sudo apt update

---------------------------------

    sudo apt install software-properties-common

---------------------------------

    sudo apt install build-essential zlib1g-dev libncurses5-dev libgdbm-dev libnss3-dev libssl-dev libreadline-dev libffi-dev wget

---------------------------------

    sudo apt-get install pip

---------------------------------

    sudo apt-get install pip3

---------------------------------

    sudo pip install Gooey

---------------------------------

    sudo apt install build-essential git ffmpeg flac libavcodec-dev libavformat-dev libqwt-qt5-dev qt5-qmake qtbase5-dev python3 python3-pip python3- 
    distutils libfftw3-dev openssl

---------------------------------

    sudo pip install numba pandas matplotlib scipy numpy==1.21.5 samplerate pyhht

---------------------------------

    sudo apt-get install build-essential dpkg-dev freeglut3-dev libgl1-mesa-dev libglu1-mesa-dev

---------------------------------

    sudo libgstreamer-plugins-base1.0-dev libgtk-3-dev libjpeg-dev libnotify-dev

---------------------------------

    sudo libpng-dev libsdl2-dev libsm-dev libtiff-dev libwebkit2gtk-4.0-dev libxtst-dev

---------------------------------

    sudo python3.9-dev libpython3.9-dev

---------------------------------
    sudo pip3 install Gooey

## Install Utilities

Sox

    sudo apt install sox

PV 

    sudo apt install pv

FLAC 

    sudo apt install flac

## GUI Deployment On Windows:

Windows 11 has a native GUI passthrough so ld-analyse will work out of the box and with gooey installed the basic vhs-decode GUI should not be an issue

For Windows 10 users, however, the issue of no GUI support is practically irrelevant as ld-analyse has a windows version and once you understand how to use it's 3 copy-paste-edit commands per tape so sticking to mixed use with the command line is normally less hassle.

## Installing xfce and using xrdp (Remote Desktop Protocol) 

    sudo apt update && sudo apt -y upgrade
    sudo apt-get purge xrdp
    sudo apt install -y xrdp
    sudo apt install -y xfce4
    sudo apt install -y xfce4-goodies
    sudo cp /etc/xrdp/xrdp.ini /etc/xrdp/xrdp.ini.bak
    sudo sed -i 's/3389/3390/g' /etc/xrdp/xrdp.ini
    sudo sed -i 's/max_bpp=32/#max_bpp=32\nmax_bpp=128/g' /etc/xrdp/xrdp.ini`

    sudo sed -i 's/xserverbpp=24/#xserverbpp=24\nxserverbpp=128/g' /etc/xrdp/xrdp.ini
    echo xfce4-session > ~/.xsession`

    sudo nano /etc/xrdp/startwm.sh

**Comment these lines to:**

    #test -x /etc/X11/Xsession && exec /etc/X11/Xsession
    #exec /bin/sh /etc/X11/Xsession

**Scroll down via the arrow key to the bottom and add these lines:**

Press Control X To save the file then press Esc to exit back to the terminal  

You will need to run the following command to start the service every time the WSL2 is closed/opened.

    sudo /etc/init.d/xrdp start

Now in Windows, use Remote Desktop Connection to access the virtual desktop.

    localhost:3390

Then log in using your username and password used for your WSL2 install.

## Helpful Links:

Finding Local Windows Drive in WSL2: https://superuser.com/questions/1107618/where-is-the-c-drive-in-the-wsl

Microsoft GUI announcement: https://devblogs.microsoft.com/commandline/the-windows-subsystem-for-linux-build-2020-summary/

Ubuntu WSL2 GUI Install: https://dev.to/darksmile92/linux-on-windows-wsl-with-desktop-environment-via-rdp-522g

WSL 2 install: https://docs.microsoft.com/en-us/windows/wsl/install-win10

Docker for WSL2: https://docs.docker.com/docker-for-windows/wsl/

What is WSL? https://docs.microsoft.com/en-us/windows/wsl/about

WSL documentation: https://docs.microsoft.com/en-us/windows/wsl/

WSL 2 Announcement: https://devblogs.microsoft.com/commandline/announcing-wsl-2/
