## Teletext


<img src="assets/images/VBI/Teletext-Test-Card-F-1994-Full-Frame.png"  width="800" height="">

*BBC Testcard F 1994 PAL VHS sample with teletext in the VBI space.*


## What Is & Was Teletext?

Starting in the 1970's and ending in 2009~2015 it was an information system widly used in the United Kingdom & Mainland Europe, with some very limited use in North America. 

Teletext data packets were embedded into the top VBI picture area on live broadcasts, this was used daily for the news, weather, BBS boards, being highly reguaded for same day stocks and sports information at a users fingertips in the analouge era there was even interactive games.

<img src="assets/images/Teletext/BBC-Shares-Teletext.png"  width="400" height=""><img src="https://user-images.githubusercontent.com/56382624/210111287-442291da-c253-4cdf-b82e-481ccf7a2ed7.png"  width="400" height="">


# PAL Teletext Extraction 

<img src="assets/images/graphics/VHS-Decode-Teletext-Decode-Workflow.png"  width="800" height="">

Thanks to [Ali1234](https://github.com/ali1234/) for the R&D into this.

Teletext decoding documentation of setup is currently being worked on, however decoding is limited to Nvida Cuda/OpenGL rather then CPU based like the rest of the decoding suite.

* [Teletext Decoder](https://github.com/ali1234/vhs-teletext/wiki)
* [Interactive Datadump](https://al.zerostem.io/~al/teletext/bbc1/1982-12-19-0027.0/)

Decode "Deconvolve" Teltext Data With 

    teletext deconvolve -c ddd-tbc INPUT.tbc

View Teltext Data With

    teletext vbiview -c ddd-tbc INPUT.tbc

This will eventually have a proper GUI viwer for extracted data.

<img src="https://user-images.githubusercontent.com/651970/84570456-7dbcc400-ad85-11ea-9c83-62511e43a74e.png"  width="600" height="">


# Generating Teletext

[Raspberry Pi Teletext](https://github.com/ali1234/raspi-teletext)

Raspberry Pi based Closed Captions & Teletext generator tool that uses the composite output, this can be used with a TRRS 3.5mm breakout jack with current pi boards or older pi models with a dedicated yellow composite RCA jack.

[HackTV](https://github.com/fsphil/hacktv#readme) / [Windows & GUI](https://github.com/steeviebops/hacktv-gui)

The HackTV application can genarate CVBS or modualted TV signals to file or pipe them to SDRs such as the FL2K & HackRF units.

## Teltext Viewer Tools

[Zapping](https://zapping.sourceforge.net/Zapping/Zapzilla.html) - Linux

