# Creating Test TBC Files

## Pick a Test Pattern

EBU Colourbars

![EBU-Colour-Bars](assets/images/Test-Patterns/EBU_Colourbars.svg.png)

SMPTE Colourbars

![SMPTE-Colour-Bars](assets/images/Test-Patterns/SMPTE_Colourbars.svg.png)

## Format Data

Convert a picture to a raw rgb48 file with ffmpeg:

`ffmpeg -loop 1 -i color_bars.png -vcodec rawvideo -t 15 -pix_fmt rgb48 928_576_rgb48.rgb`

## Encode Data

Run the ld-chroma-encoder:
   
`ld-chroma-encoder 928_576_rgb48.rgb 928_576_rgb48.rgb.tbc`

Then link the output `.tbc` file to a `.u16` file so cvbs-deocode knows the format of the data:
   
`ln -s 928_576_rgb48.rgb.tbc 928_576_rgb48.rgb.tbc.u16`

## Decode Data

Run the output though cvbs-decode:
   
`cvbs-decode 928_576_rgb48.rgb.tbc.u16 out/928_576_rgb48.rgb.tbc.u16 -f 4fscpal --pal`

Black SNR should be in the 95~98dB range.

## Open Result in ld-analyse

