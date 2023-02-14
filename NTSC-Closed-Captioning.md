The NTSC format in brodcast and release media tyipyically contained Closed Caption data that allowed various consumer equipment to super-impose dialog subtitles over video.

It should be noted that only NTSC media will have Closed Caption data PAL uses [Teltext](PAL-Teltext-Subtitles)

## Genarating Closed Caption Signals

[Ali1234's Raspberry Pi Teltext/Closed Captions genarator](https://github.com/ali1234/raspi-teletext) can genarate an live composite signal with complient cea608 CC signals.

## Reading Closed Caption Data

ld-process-vbi can read the Closed Caption data that is encoded into the visible frame area of the picture.

Simply run the command on your .tbc file:

    ld-process-vbi my_ntsc_source.tbc

This will generate the NTSC Closed Caption fields data in the JSON metadata file.

## Generating a SCC file

SCC is the Scenarist Closed Caption format V1.0 and uses .scc as the file extension.  SCC is the only supported output from ld-decode tools as the format keeps the closed caption data intact (i.e. no commands or other special data is lost in the convertion).

To generate an SCC file use a command line such as:

    ld-export-metadata --closed-captions /home/sdi/Decodes/cinder/cindys1.scc /home/sdi/Decodes/cinder/cindys1.tbc.json

This will create the required SCC file (this file is readable in any text editor if you'd like to view the contents).

## Converting the SCC file to SRT

SRT is a format commonly used in tools such as the VLC media player and allows the player to overlay subtitles during video playback:

![](assets/subtitles/vlc_example1.png)

To convert the SCC format file into SRT (and other common formats) you can use a tool like ttconv.  The tool has an online test page allowing you to upload the SCC file and get a converted SRT in return:

![](assets/subtitles/ttconv_example1.png)

This tool is available from [the ttconv github](https://github.com/sandflow/ttconv), the test page is available from [this link](https://ttconv.sandflow.com/)

# SCCYOU

https://github.com/amiaopensource/sccyou

sccyou is a bash script that allows easy generation of standard .srt files


## PBS Time and XDS

<https://discordapp.com/channels/665557267189334046/687532251868823553/1065906289173082112>

<https://discordapp.com/channels/665557267189334046/687532251868823553/1066031886159327363>


<https://discordapp.com/channels/665557267189334046/687532251868823553/1066057549037699082>

drfsupercenter — 20/01/2023 18:12
XDS Channel Station Call-Sign:
XDS Current Scheduled Start Time: 21:00 on Day 30 of Month 09
XDS Current Program Name: VOTE 2004 PRESIDENTIAL DEBATES
XDS Rating: N/A
XDS Channel Name: ABC
XDS Channel Station Call-Sign:
XDS Current Length of Show: 02:00 XDS Current Elapsed time: 00:02:15

<https://discordapp.com/channels/665557267189334046/687532251868823553/1066067285674037369>
