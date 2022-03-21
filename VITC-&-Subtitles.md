VITC - Virtical Interval Time Code

FFMPEG extraction

`ffmpeg.exe -i VITCInput.mp4 -vf "readvitc=scan_max=-1,metadata=print:file=vitc.txt" -f null -`

There is CC or **C**losed **C**aptions in most TV broadcast recordings and some VHS releases

Thanks to Ali1234 for the R&D into this.

VHS-Teltext Traslator

https://github.com/ali1234/vhs-teletext

Raspberry Pi based CC generator (Uses Composite, can be used on TRRS 3.5mm jack current pi's or older pi's)

https://github.com/ali1234/raspi-teletext
