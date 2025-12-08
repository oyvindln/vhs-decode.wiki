# Contact


Harry Munday (UK - GMT Time) (harry@opcomedia.com) (Discord: therealharrypm)

For questions, live demonstrations or just general support regarding the project I am the best to reach out to for directions.

Hello, I'm the documentation writer, I also direct software workflow developments, I also dabble in hardware side of the family of projects.

Software: LD-Decode, VHS-Decode, CVBS-Decode, HiFi-Decode, TBC-FL2K-Player, CXADC Driver, RTL-SDR HiFi-Decode, TBC-Video-Export.

Hardware: CX-Cards, DomesDay Duplicator, RTL-SDR, MISRC.


## Official Social Media Pages


- [Twitter](https://twitter.com/vhsdecode)
- [Instagram](https://www.instagram.com/vhsdecode/)
- [Odysee](https://odysee.com/@vhs-decode:7)
- [Reddit](https://www.reddit.com/r/vhsdecode/)
- [Discord](https://discord.gg/pVVrrxd)


# Wording and naming 


The order of explaining and demonstrating the projects one should keep in mind.

The 3 part process is as follows:

`FM RF Archival` + `Software Decoding`

`Hardware FM RF Capture` --> `Decoding FM Audio to PCM Digital` & `Decoding FM Video to 4fsc CVBS or S-Video digital .tbc files` 

`Decoding chroma & luma from CVBS or S-Video .tbc files` --> `Encoding digital YUV 10-bit 4:2:2 video files`.


<img src="assets/images/Signal-Examples/Signals-Path-Of-Decode-2.png"  width="1000" height="">


## Capture


- `FM RF Capture` 

This should be referred to as the `FM RF Archival Method` as it's the most direct and clear definition, as capture should not be conflated or limited by association with any particular hardware product or software processing chain, its just the ingest method for the decode projects in generic PCM samples, but an archival method in of its self using any viable [analogue to digital converters](https://github.com/oyvindln/vhs-decode/wiki/workflow-guide) with enough sampling rate and suitable frequency input range per format.

It's the equivalent of just capturing PCM lossless audio from microphones or baseband (linear/non-modulated) tape directly in concept and data formatting it is a standard waveform just like audio, you can literally open a FLAC compressed archive and cut individual fields/frames out of a signal and decode it via any standard audio editing DAW the diffrance is just a few zeros from `KHz` to `MHz` of bandwith.


<img src="assets/images/Signal-Examples/ocenaudio_vhs_rf_whole_frame_2_fields_split_view.png" width="600" height="">

> [Munday Demo Tape](https://archive.org/details/vhs-decode-munday-demo-tape-2022) (30sec) split visual view selection and 2 decoded fields or 1 whole interlaced frame showed in the signal file/spectrogprah domain. 


## Processing


[YouTube Demo Video](https://www.youtube.com/watch?v=Xb128g617sg)

- `FM RF Decoding`

This should be accurately referred to as software defined decoding or demodulation, time base correction, baseband processing & colourising data. 

- Software Tape Decoding (FM RF to 4fsc S-Video/CVBS on file `.tbc`)
- Software VBI data reading, Dropout concealment, Audio Alignment
- Software Chroma/Comb Decoding (`.tbc` to YUV Video)
- FFmpeg based video rendering and export tool. (tbc-video-export)

So when stating a workflow of a example using the projects its best to state, RF captured via xyz at its msps rate and bit-depth, Decoded with vhs-decode & hifi-decode with xxx commit version. clear enough to replicate results if archives are provided.

This is a clear way of avoiding conflation as people have done in the past calling vhs-decode / ld-decode the "domesday method" which is wholesale misleading in both scope and accessibility of RF Capture and the current ever evolving state of decoding.

- `Post Processing`

Interlaced output files from the decode workflow can be processed via de-interlacing to progressive with modern filters such as QTGMC, and easily edited in a lossless format in/out like FFV1 with DaVinchi Resolve today for example is also nice to be clear on alongside config as a poor config can lead to poor results no matter the initial quality source.


# Who is this document for and why?


This document is being made after a certain poorly written hack a day article, we love media coverage but hate when it promotes out of date information and lacks breaking down the most important aspect, that <u>the initial FM RF capture is the preservation method</u> and is very much so agnostic or universal on practically all analogue tape formats using FM modulation.

We can safely say that analogue capture has hit its end in terms of technological acquisition, and archival, now processing it into images, sound and digital data is what vhs-decode/hifi-decode/cvbs-decode/ld-decode endeavours to provide for those archival captures right now and into the far future with the suit being possible to deploy in a entirely self-contained archive today on Windows for example, but with Linux based development and MacOS support.

It should be clearly stated that this is not just a single project, in fact it's a highly accessible media-preserving toolset with a family of projects and developers, tinkers & enthusiasts working together to improve archival and preservation of analogue media in the digital domain, entirely replacing lower quality, old and cost inflated methods, allowing anyone with standard computing hardware to get better than restoration house results at home.

The RF Capture projects & hardware in order of development is CXADC (Driver for PCI/PCIe 1x CX Cards) & DomesDayDuplicator (USB 3.0 based solution), The [RTLSDR](RTLSDR) has also been added for use in HiFi Audio capture and real-time decoding via [GNU Radio](https://www.gnuradio.org/) scripts.

The Decoding projects and tools are in order of development 

[LD-Decode](https://github.com/happycube/ld-decode/wiki), [VHS-Decode](https://github.com/oyvindln/vhs-decode#readme), [CVBS-Decode](https://github.com/oyvindln/wiki/CVBS-Composite-Decode), [HiFi-Decode](https://github.com/oyvindln/vhs-decode/wiki/003-Audio#hifi-decode-hifi-rf-into-audio-installation-and-usage), [TBC-To-Analogue-FL2K](https://github.com/oyvindln/vhs-decode/wiki/TBC-To-Analogue), [RTLSDR-Decode](RTLSDR), [tbc-video-export](https://github.com/JuniorIsAJitterbug/tbc-video-export).


The projects are all under the DomesDay86 discord community umbrella with members sharing code, sample data and generally assisting and advancing each other's works, with core members and developers in the United Kingdom, United States, Scandinavia & Mainland Europe, and a truly global userbase.


# Tape Decoding & HiFi Decoding 


To see more expanded diagram examples see the [The Visual Diagrams Page](https://github.com/oyvindln/vhs-decode/wiki/Diagram-Visuals).

<img src="assets/images/graphics/VHS-Decode-Continuous-New-2023-Consumer-Workflow-Clockgen-Current.png" width="800" height="">

After FM RF capture analogue media can then be decoded to the Time Base Corrected format this uses [4fsc sampling](Signal-Sampling) in non-square pixels, this provides the full signal area, covering all possible information in the visible and non-visible areas, it also allows backwards support for playback to analogue systems as media see [Analogue Playback](TBC-To-Analouge) for more information.

Unlike conventional capture, Closed Captions, Teletext, VITC timecode, VITS test signals and more can all be recovered and even re-created digitally.

These TBC files can be played and inspected with `ld-analyse` (GNU radio too!), and easily 1 command encoded into standard colour or black & white video files in codec formats such as FFV1 for further use or direct archival.


## The Main Benefits


- Source Signal Archival (Tape FM information is preserved)

- Smaller Archives Compared to lossless V210 & JPEG2000 (FLAC FM RF Data)

- Full-Frame (4fsc) Composite & S-Video in a file format (full baseband processing in software)

- Full VBI space and information preservation

- Software Time Base Correction (alongside levels controls in the baseband domain)

- [PAL Tranform 3D](https://www.jim-easterbrook.me.uk/pal/) (Only way for use on 1" Type-C and 2" Quad outside of the BBC archives) 



## Software extraction of Vertical Blanking Interval (VBI) data such as:


- [Closed Captions](https://github.com/oyvindln/vhs-decode/wiki/NTSC-Closed-Captioning) (CC) Subtitling found on broadcast airings and NTSC/PAL home TV/Movie releases.

- [Teletext](https://github.com/oyvindln/vhs-decode/wiki/PAL-Teletext-Subtitles) - UK/European Subtitles & Information Boards

- [VITC](https://github.com/oyvindln/vhs-decode/wiki/VITC-SMPTE-Timecode) - Vertical Interval TimeCode, widely found in broadcast and SVHS tapes.

- [VITS](https://github.com/oyvindln/vhs-decode/wiki/VITS-Vertical-Interval-Test-Signals) - Vertical Interval Test Signals, widely found in broadcast.


# Is this new technology?


Nope, the analogue to digital converter in the DomesDayDuplicator and the CX Cards are both using hardware from 2000~2002 era, but this is the first fully open-source workflow that has a built-up a hardware and software tool chain anyone can deploy and that is truly future proofed due to being entirely open-sourced using universal raw data and standard waveform data formats. 

Now anyone who is well-informed will know Cube-Tec have their own version of RF capture called "RF Direct Transfer" under the "QUADRIGA" line, however all processing is via a "black-box" solution using an FPGA based system, aimed primary at broadcast stable formats like BetaCam/BetaCam SP, witch vhs-decode has the ability to support, alongside already supporting SMPTE-C and Umatic formats. However, what there solution fails to offer is an open source method to use the RF data captured, nor a universal decoded file format as they used DPX image sequence data rather than generic GREY16 data that can be piped to a DAC to produce CVBS/S-Video playback as the `.tbc` format is a file system equivalent D2/D3 videotape. 


## The RF Capture Hardware


We have a few standardised RF Capture devices.

------------

[DomesDay Duplicator (DdD)](https://github.com/harrypm/DomesdayDuplicator)

This is a "plug & play" USB 3.0 capture device that works on Windows/Linux/MacOS, with original fabrication & flashing docs having been expanded, so that anyone can order and build at home at the parts cost without technical know how past using a webpage and cutting some pins. 

------------

[CX Card](https://github.com/happycube/cxadc-linux3#where-to-find-current-pcie-1x-cx2388x-cards--notes) 

The first capture hardware of the projects, a PCIe 1x based computer add-in card, PCIe version was standardised due to noise performance and ease of modification.

------------
 
[MISRC](https://github.com/Stefan-Olt/MISRC)

The MISRC is an expanded platform based on the DdD, but with duel ADC channels and provisions for 4 channels of audio (and can be expanded more for sync/headswitch capture) it's aimed as a USB 3.0 equivalent of the clockgen mod workflow, but easily re-fit with new chips later down the line.

------------

[Clockgen Mod](https://github.com/oyvindln/vhs-decode/wiki/Clockgen-Mod)

Allows for multiple CX Cards to capture synchronised RF off Video/HiFi paths, alongside linear and or hifi baseband audio output from decks via off shelf PCM1802 boards. 

<img src="assets/cxadc-clockgen-mod/Sony_ILCE-7RM3_2024.05.02_01.54.38.jpg" width="650" height=""><img src="assets/images/Hardware/External-Clock-CX-Card/cxadc-clock-generator-audio-adc-pc-connections.png" width="280" height="">

------------

[AD4857 Amplifier](https://github.com/oyvindln/vhs-decode/wiki/Amplifyer-Setup-Guide) 

A key addition to the FM RF tapping and capturing workflow, this high impedance amplifier allows you to replace the on-board gain stage of the CX Card or extend cabling with ease or use any off-shelf ADC with matched output impedance. 


# Media Examples


RAW & Processed data can be directly obtained for viewing or presenting the projects [here](https://github.com/oyvindln/vhs-decode/wiki/Submitting-&-Downloading-Sample-Data).

> [!NOTE]  
> While this media is publicly available, we respectfully ask for it to be correctly attributed to the contributors of the community as this segment of the project is 100% community member driven.

There are a few people from the community/discord who have published their media online and their channels are listed below the reason why Odysee is liked is due to zero processing or transcoding of media files witch makes it ideal compared to YouTube witch requires heavy upscaling or black image data will be utterly crushed by compression artefacts and SD video is quite unusable.


[Official Tape/CVBS Odysee](https://odysee.com/@vhs-decode:7) - Harry Munday

[The Rewinding](https://odysee.com/@therewinding:4) - MrCarter

[The Video Dump Channel](https://www.youtube.com/@videodumpchannel) - Jitterbug

[Zcooger](https://odysee.com/@Zcooger:1) - Zcooger


# Page End


- [Home](Home)
- [Decode Releases](https://github.com/oyvindln/vhs-decode/releases)