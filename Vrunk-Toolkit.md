# Vrunk Toolkit 


Made by vrunk11 on the DD86 Discord, is a tool kit for processing video.


# List of Tools


## YUV to YCbCR


`yuv2ycbcr`

Converts YUV frames to YCbCR frames.

Example:

    yc2cvbs.exe -l Vhs.tbc -c Vhs_chroma.tbc | ld-chroma-decoder.exe - --input-json Vhs.tbc.json -p y4m -f pal3d Vhs.y4m

Example:

    yc2cvbs.exe -l Munday-Walking-Around-Garden.tbc -c Munday-Walking-Around-Garden_chroma.tbc | ld-chroma-decoder.exe - --input-json Munday-Walking-Around-Garden.tbc.json -p y4m -f pal3d Munday-Test.y4m


## Y/C to CVBS


Converts S-Video to CVBS (TBC Files)

Example:

    yc2cvbs.exe -l INPUT.tbc -c INPUT_chroma.tbc -s p | ffmpeg -f rawvideo -pix_fmt y16 -video_size 1135x626 -i - -f rawvideo -c:v rawvideo OUTPUT_CVBS.tbc

Example:

    yc2cvbs.exe -l Vhs.tbc -c Vhs_chroma.tbc -s p | ffmpeg -f rawvideo -pix_fmt y16 -video_size 1135x626 -i - -f rawvideo -c:v rawvideo Vhs_combined.tbc