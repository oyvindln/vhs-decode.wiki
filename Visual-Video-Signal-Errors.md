## Encyclopaedia of Video Signal Errors 


This is doc much required for archival, understanding what is a result of errors of recording onto media, physical damage on the media to errors of capture and software decoding is only possible if you understand visually.

Knowing what your looking at is key to getting the best possible results out of any media preservation or image/signal analysis.


> [!IMPORTANT]  
> `Right Click` --> `Open Image In a new tab` to view full-size images you may miss details in a scaled page preview of them!


## How to make an export


> [!TIP]  
> Inside ld-analyse do <kbd>CTRL</kbd>+<kbd>S</kbd> to save the current frame as a PNG file.

This will save what's displayed, we use the luma or Y channel only for error examples mostly, but errors are more variable for colour as it has to interact with the chroma-decoder, and a fully decoded to video file colour image should be made before calling it an actual error and both should be submitted.


## Clean Capture & Decode


This is achieved there are little to no errors in the top VBI area or the active picture area, and the lines are consistent with each other, as can be observed with the Y/Lumma channel 4fsc examples below.

<img src="assets/images/example-media/Signal-&-Capture-Errors/Clean-Decoded-Macrovision_2023-03-25_04-43-09.tbc.png" width="400" height="">

> VHS PAL (Inspector Gadget 1999) - With MacroVison & Closed Captions

<img src="assets/images/example-media/Signal-&-Capture-Errors/frame_pal_source_ar43_37350_Video8_Tape_2_2024_02_12_19_08_54_tbc.png" width="400" height="">

> Video8 PAL 1995


## TBC Failure


This is where the image is skewed, fields are miss-aligned, and there is lots of grainy noise in the image.

<img src="assets/images/example-media/Signal-&-Capture-Errors/frame_pal_source_176_family-cut-16msps-8bit.tbc.png" width="400" height="">

> [!NOTE]  
> This is a *simulated image* from a 40msps source, down-sampled RF data can result in loss of key signal information and result in issues like this, as when viewed fully the fields are not aligned. 


## RF Signal Loss


When a heavy signal loss occurs this is called "snowing" as it's similar to looking at a snowstorm through a window.

Note the white line is harder than a normal dropout.

<img src="assets/images/example-media/Signal-&-Capture-Errors/Heavy-RF-Signal-Loss-Snowing.png" width="400" height="">


## RF Signal Dropout 


These are dropouts or hard information loss on the physical tape, assuming there is no video head damage.

Small

<img src="assets/images/example-media/Signal-&-Capture-Errors/frame_pal_source_228_40msps-DdD-raw.tbc.png" width="400" height="">

Medium

<img src="assets/images/example-media/Signal-&-Capture-Errors/VHS-Dropout-Xmas-1989.png" width="400" height="">

Large 

<img src="assets/images/example-media/Signal-&-Capture-Errors/VHS-Dropout-Large-Xmas-1989.png" width="400" height="">

LaserDisc

<img src="assets/images/example-media/Signal-&-Capture-Errors/LD-Dropouts-British_Garden_Birds_DD86-DS1_Side1.png" width="400" height="">

Dropouts are normally due to disc rot and are normally hard black.


## Dirty Head 


<img src="assets/images/example-media/Signal-&-Capture-Errors/frame_pal_source_ar43_14998_RIMD_1971_VHS_tbc_single_dirty_head.png" width="600" height="">

This is ware one field has a drastically different SNR when being slowly clogged. 


## Head Clog


<img src="assets/images/example-media/Signal-&-Capture-Errors/frame_pal_source_y_ar43_16630_RIMD-1971-VHS.tbc.png" width="600" height="">

One head is clogged causing one field to be filled with heavy "snow" dropouts.


## Cross Hatch (Diamond)


More common on NTSC Media

<img src="assets/images/example-media/Signal-&-Capture-Errors/Cross-Hatching-frame_ntsc_source_409.png" width="600" height="">


## Waving RF Interference


This is a very fine pattern to notice in motion very apparent on digital displays.

Chroma-Decoded Colour

<img src="assets/images/example-media/Signal-&-Capture-Errors/Wavy-RF-Interferance-Judgment-Day-1997-Colour.png" width="600" height="">

Luma TBC Image

<img src="assets/images/example-media/Signal-&-Capture-Errors/Wavy-RF-Interferance-Judgment-Day-1997-Luma.png" width="600" height="">

> [!NOTE]  
> This capture has the head switch position moved into the H-Sync area.


## Sync Loss Error 


https://github.com/oyvindln/vhs-decode/assets/3205312/20f50c02-f510-47ad-babc-99ed2ac41c85


## Horizontal Frame Jitter

https://github.com/oyvindln/vhs-decode/assets/3205312/2580d6d2-dc29-4541-a6df-c2a618802843


## Horizontal Line 

Example from [issue #166](https://github.com/oyvindln/vhs-decode/issues/166#issuecomment-2600979826)

https://github.com/user-attachments/assets/831d437f-a272-467e-81b7-af9b6b2e87dc

Fixed 

https://github.com/user-attachments/assets/b7743e2d-ad70-4bc7-b7a1-fc30792a9c1a


# Credit & References


[AV Artefacts Atlas](https://www.avartifactatlas.com/)

Compendium Of Image Errors In Analogue Video / Kompendium Der Bildstorungen Beim Analogen Video 2012 - ISBN 978-3-85861-381-7

Harry Munday - Personal Archives 

DomesDay86 - Community & Members


# Page End