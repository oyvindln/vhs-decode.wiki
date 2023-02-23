## What Is & Was Teletext?

It was an information system that was embedded into the top VBI picture area on live broadcasts, this was news, BBS boards, weather and even games.

![Goodbye Teltext](https://user-images.githubusercontent.com/56382624/210110981-ccacf00f-2225-40ec-a790-bb8d200bf41f.png)

![Teletext](https://user-images.githubusercontent.com/56382624/210111287-442291da-c253-4cdf-b82e-481ccf7a2ed7.png)

# PAL Teletext Extraction 

Thanks to Ali1234 for the R&D into this.

* [Teletext Decoder](https://github.com/ali1234/vhs-teletext)
* [Interactive Datadump](https://al.zerostem.io/~al/teletext/bbc1/1982-12-19-0027.0/)

Decode "Deconvolve" Teltext Data With 

    teletext deconvolve -c ddd-tbc file.tbc

View Teltext Data With

    teletext vbiview -c ddd-tbc /home/itewreed/nfs_local/decoded/tape03/tape03_07_pro7_mcchartshow.tbc

This will eventually have a proper GUI viwer for extracted data.

![Ali's Teltext Viewer](https://user-images.githubusercontent.com/651970/84570456-7dbcc400-ad85-11ea-9c83-62511e43a74e.png)

# Generating Teletext

[Raspberry Pi Teletext](https://github.com/ali1234/raspi-teletext)

Raspberry Pi based Closed Captions & Teletext generator tool that uses the composite output, can be used on TRRS 3.5mm jack current pi boards with breakout cables or older pi models with dedicated yellow composite RCA jack.

## Teltext Viewer Tools

https://zapping.sourceforge.net/Zapping/Zapzilla.html
