# Legacy Docs

This is a doc with the pre-integration install docs of 2022, to avoid confusion its moved here.


## Installation


### Required Dependencies To Install


Install Sound File

    sudo pip3 install -I soundfile==0.10.3.post1

Install GNU Radio

    sudo apt-get install gnuradio

Install Zmq

    sudo apt-get install libzmq3-dev


## Getting HiFi Decode 


[VideoMem's HiFi Decode Branch](https://github.com/VideoMem/ld-decode/tree/hifi-decode)

`git clone https://github.com/VideoMem/ld-decode.git`

`cd ld-decode`

`git checkout hifi-decode`

Rename the new ld-decode folder to hifi-decode.


## How to update?


Use while inside the directory

    git pull hifi-decode

