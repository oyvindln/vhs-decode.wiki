# RF Tap Installation Guide

Next Page [The RF Capture Guide](https://github.com/oyvindln/vhs-decode/wiki/RF-Capture-Guide)

## First please look at [The Tap list Example VCR's](004-The-Tap-List) and see if your VCR or similar has been added to the list or just want real-world visual examples of tapped decks, the method you wish to go is upto you but soldering is recommended!  

# Soldering-Free Setups

While soldering is **encouraged and quite easy in practice** it can be scary to some and to get started, we understand some people might not want to take an iron to there VCR, especially a higher-end one.

This **does not mean** however you can neglect the basics of cleaning your VCR heads and checking it over, as it's a mechanical machine just like a car or any other tool it requires some level of care read more below for basic information on that.

### DuPont Pin Method

Sony/Sanyo decks normally have 2.54mm pin-header test points

[DuPont Female to BNC](https://www.aliexpress.com/item/1005004394809131.html?) / [DuPont Male to BNC](https://www.aliexpress.com/item/1005004385167455.html?) / [SMA to DuPont Female](https://www.aliexpress.com/item/1005004381724856.html?) adapters.

(These can be made at home with RG316 & 26AGW copper wire via soldering iron/crimper and heat shrink)

[Heres an good Example](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List#sony-slv-677hf) (This applies to VHS/Beta/Video8/High8)

If you go the Dupont pin method use an In-line Capacitor (Limits signal draw to allow for live playback alongside RF capture) [Aliexpress](https://www.aliexpress.com/item/4001006213158.html) / [Amazon US](https://www.amazon.com/DC-Block-Connector-Include-SMA-MF-50KHz-8GHz/dp/B07JR5ZNW7)

<img src="assets/images/vhs/Sony-SLV-677HF/Sony-SLV-677HF-Dupont-Tap-Croped-Papapishu3230.jpg"  width="500" height="400">


### BNC Probe Method

BNC probes can be used for a solderless hook-up, but may not have as reliable signal and can easily be knocked free, unlike a soldered and mounted RF Tap.

[BNC Algator](https://www.aliexpress.com/item/4000026701711.html?) / [BNC Hook](https://www.aliexpress.com/item/33061527421.html?) / [BNC Standard](https://www.aliexpress.com/item/1005003950007418.html?)

[BNC Banana](https://www.aliexpress.com/item/4000068675886.html?) + [Banana Pin Probes](https://www.aliexpress.com/item/1005001626256474.html?)

<img src="assets/images/vhs/Panasonic-AG5620/Panasonic-AG5620-Sony-NEX-3N-2022.09.16-07.30.12.JPG"  width="500" height="400">

## Jig Method 

<img src="assets/images/Video8-&-Hi8/Sony-Digital8-DCR-TRV840/Sony-DCR-TRV840-Jig-Attached-PXL_20230217_183942830.MP.jpg"  width="400" height="500">

At the back of some Sony camcorders, the battery area, there is a rubber grommet once removed exposes the Jig connection point for testing this is normally 16/18/20 pin ribbon connectors.

[Jigs (Unpopulated)](https://www.aliexpress.com/item/4001156449357.html?) / [Jigs (With 2.54mm pins)](https://www.aliexpress.com/item/1005003713202720.html?) / [Flex Cables](https://www.aliexpress.com/item/32916422564.html?)


*(Not always the best methods, but better than nothing if soldering is not physically possible)*

# Helpful Videos for Absolute Beginners

[The NASA Standard of Soldering](https://www.youtube.com/watch?v=_RXugDd0xik)

[Beginner's Guide to Soldering Electronics](https://www.youtube.com/watch?v=M2Jf8cebwCs)

[Electrical Components Guide](https://www.youtube.com/watch?v=6Maq5IyHSuc)

How to use a Digital Multi Meter (DMM):

[Voltage Measurement & Basic Usage](https://www.youtube.com/watch?v=ZBbgiBU96mM)

[Current Measurement](https://www.youtube.com/watch?v=EVFkKBFJsZg)

[Resistance & Continuity](https://www.youtube.com/watch?v=InJhgwmj2So)

# Tooling & Equipment

You will need the following items

## Essentials

* Philips & Flathead Standard Screwdrivers

* Side Cutters / Sharp Scissors

* A Soldering Iron the [PIENCL](https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron/) or [RHAEGON](https://www.rhaegontools.com/products/soldering-iron) are great options with accurate temperature control.
* Heat Shrink / Electrical Tape / Hot-Glue (These are for insulating cables and connections)

Note the RHAEGON comes in a kit with basic Solder/Flux/Tweezers/Cleaning Spouge

Optional but worth it for anything related to electronic's work

* Automatic Wire Strippers ([Stanley Fatmax](https://www.amazon.co.uk/dp/B00CD24EAK/) or equivalent quality)
* A Basic True RMS Digital Multi Meter (DMM)

Modern Combo DMMs like the [OWON HDS2102S](https://www.aliexpress.com/item/1005003764438360.html) are a Digital Multimeter, Oscilloscope & a Waveform/Tone Generator in one unit.

## Building a Soldering Kit

* 60/40 Leaded Solder (2~5% Flux, Lead-free can work too)
* Flux [MG Chemicals 8341](https://www.google.co.uk/search?q=MG+Chemicals+8341) 50ml jar recommended
* [Metal Soldering Wireball Cleaner](https://www.aliexpress.com/item/1005001728288287.html)
* [Solder Wicking](https://www.aliexpress.com/item/4000223420439.html) - Generic or SuperWick/GootWick
* [More TS100 Type Tips](https://www.aliexpress.com/item/1005004444193347.html) - For PINCEL
* [More 900M Type Tips](https://www.aliexpress.com/item/1005003707336091.html) - For RHAEGON

## Basic Parts for making an RF Tap

* 2-4x 50ohm BNC connector, normally a [premade bulkhead](https://www.aliexpress.com/item/4000981154513.html), or [solderable thread mounted](https://www.aliexpress.com/item/4000639816847.html).
* 50-100cm of [RG316](https://www.aliexpress.com/item/32726071013.html) or [RG178](https://www.aliexpress.com/item/32879341402.html) 50Ohm coaxial cable.
* 10uf Capacitors [standard assorment](https://www.aliexpress.com/item/1005003276169319.html?) or audio grade like Nichicon if you like.

### Connection Cables

* [Direct BNC to BNC](https://www.aliexpress.com/item/32530974771.html?)
* [50Ohm BNC to BNC Cable](https://www.aliexpress.com/item/1005004558208116.html?)
* [S-Video to BNC](https://www.aliexpress.com/item/1005003333398231.html)

* [20pin Jig (Unpopulated)](https://www.aliexpress.com/item/4001156449357.html?)

* [20pin Jig (With 2.54mm pins)](https://www.aliexpress.com/item/1005003713202720.html?)

* [DuPont Female to BNC](https://www.aliexpress.com/item/1005004394809131.html?)

* [DuPont Male to BNC](https://www.aliexpress.com/item/1005004385167455.html?)

* [20pin Flex Cable](https://www.aliexpress.com/item/32916422564.html?)

* [SMA to DuPont Female](https://www.aliexpress.com/item/1005004381724856.html?)

Note on **White CX Cards** you use the S-Video Luma pin for the RF input, this can be modified for a BNC if desired.

## Notes

**Note** Having a 3rd arm holder with at least 2 metal clips is very helpful to hold connectors and the cable steady while soldering.

**Note** The RHAEGON iron generally comes in a kit with basic flux, cleaning spouge, 2 ESD tweezers and a roll of 240c melting point lead free solder, ware as the PINCEL can run off USB-C PD or DC power and tips can be hot swapped on the fly.

**Note** A clean & tinned soldering tip is a happy long lasting tip.

**Note** The In-line capacitor method is generally a coverall at the 10uf mark, 3.3uf-100uf range work fine but 10uf was standardised as its widely available and has worked perfectly with several VHS/SVHS/Betamax decks.

## Cleaning Supplies

This is all you need for cleaning the head drum & VCR tracks boards and plastics even a light servicing can make a world of difference in reliability of a VCR.

* 99.9% IPA (Isopropanol/Rubbing alcohol) (Don't use on rubbers)

* Wet Wipes & Paper Towels (General Cleaning)

* Nail Wipes & Printer Paper (Cleaning of VCR head/tracks)

* Cotton Buds (Q-Tips)

For initial board cleaning and removal of dust and other surface contaminants also recommended is:

* WD40 Electronics Cleaner (Arsol Liquid Version of WD40 basically) 

* Assortment of Brushes

## Maintenance Supplies

* WD40 [Multipurpose Oil](https://www.amazon.co.uk/dp/B00QKE6ZS6/) (Metal Bearings, Pinch Roller etc)

* [Super Lube® Multi-Purpose Synthetic Grease](https://uk.rs-online.com/web/p/greases/1847967) (PTFE) (Plastics, Cogs) Loctite 399420

* White Lithium Grease (Metal Track Guides Only)

**Note!** for Betamax players using only alcohol-wetted paper is recommended for head cleaning as they will catch easily on anything else.

# Step 00: Inspect Your VCR

Firstly before you start check the model number on the top lid and back lable then & open the lid/top panel be careful around the edges on metal ones as it can cut though skin if run across the edge carelessly. 

### Colour Atlas of Hardware

This varies based off year and type of deck but lower end has more all in one IC's and older higher end has more physical dedicated boards for each processing task.

Numbered Markings 

- This is the NV-HS650 test point locations for signals.

Left Hand Side

- Pink - TV Modulation & De-modualtion pack
- Golden Yellow - Audio Processing
- Bright Yellow - Video Processing

Middle

- Purple - Head Amplifyer Board
- Blue Box - VCR Loading & Playback Mecanical System or "Mech"
- Yellow Circle - VCR Head Drum & Connection Board
- Green Circle - Tape Guides & Guide Path
- Light Blue Left - Erase Head
- Orange Circle - Linear Audio or Edge Track Audio Heads
- Light Blue Right - Pinch Roller 

Right Hand Side 

- RED - AC Power Supply Stage 
- Green - DC Power Supply Stage 

<img src="assets/images/vhs/Panasonic-HD630/Panasonic-HD630B-Test-Points-Marked-Atlas-Sony-ILCE-7RM3-2022.10.01-16.01.17.jpg"  width="600" height="">

Always Inspect & clean a VCR before running a tape though, it is the best first action, not only so you don't contaminant or break your tapes but your its self deck, if its in good working order and already been serviced just clean the heads.

Always remove the little head cleaner off the the side of the drum if there is one, as they are just dirt spreaders and your ready to go.

Check that tape guide tracks are well lubricated if it looks shiney then theres not enough. Pinch rollers barings can be lubricated with a drop of oil, and guides can be cleaned with wipes then use 99.9% Isopropanol.

Once cleaning has finished dubble check, if there is signal issues always good to check if there is cracked solder joints on the head drum from trasport.

**NOTE!** Be careful to not touch the mains power supply area this can shock you and or kill you if you bridge the AC stage but generally, these have metal shielding and are isolated off to one side of the VCR always service equipment after it has been un-plugged and discharged of power.

---

**Plastic back units** can be marked and then poked through and slowly rimmed into a round hole via soldering iron at 340°C be careful not to overdo it, and cut the excess off with cutters for a flush mounting of your connector this is the easiest mod and looks very clean if you mark it properly.

**Metal Units** may require a 1/2-inch drill bit ideal for bigger Bulkhead pre-made cables this is useful on decks like the MD/AG/BR lines of SVHS decks which normally have blank or user-replaceable add-in module panels for external deck control boards.

---

#### Components that are involved:

Here is a £1 Coin & an AA Battery for size reference.

100uf 16v, 10uf 50v, 10uf 25v, - Electrolytic Capacitors (Caps)

BNC Mountable Plastic Solder-able, BNC Bulkhead Metal Pre-Made.

<img src="assets/images/Hardware-Guide/Caps-BNC-Sony-ILCE-6000-2022.10.10-15.35.12.JPG"  width="600" height="400">

Here's the PINECIL with a built-up kit.

<img src="assets/images/Hardware-Guide/Tools-Sony-ILCE-7RM3-2022.10.12-20.11.38.JPG"  width="600" height="400">

Here's the Rhaegon RJ2090 iron with what comes in the box.

<img src="assets/images/Hardware-Guide/Rhaegon-RJ2090-Soldering-Kit-Sony-ILCE-6000-2022.12.26-13.35.59.jpg"  width="600" height="400">


# Step 01: First find your video RF and or HiFi test points:

This list is a work in progress based on service manuals and direct user experiences and may not include every possible name but covers the majority of VCR's.

**Note!:**

Most decks will also have a composite test point which can be useful for adding a composite output on SCART-only decks.

**Note!:**

If your VCR was serviced likely there are some pen marks on the board at test point locations.

## How to read service manuals

In modern manuals the servicing book will directly correspond to labels physically on the boards in older manuals, they will look like TW1000 (but be TW1 on the board) or for example, HiFi on the AG-7150 is TP4707 in the manual but just 707 on the label it's sometimes confusing if you're not used to reading them or probing every test point.

There is always contrasting arrows showing the signal path on service manual diagrams, trace the line to find test points along the signal path.

`Heads --> Amplfication --> Test Points --> Video Processing --> Video Playback`

## Test Point Names

**Video FM RF Signal:**

RF Y, RF C, RF Y+C, V RF, PB, PB.FM, V ENV, ENV, ENVE, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE

**HiFi Audio FM Signal:**

HIFI, A.PB, A FM, Audio FM, A-Out, A ENV, HIFI Envelope, FM Mix Out




## Types of Test Points

Test points vary in type generally all are through-hole.

Consumer Decks will have bar style and floating bar style test points with floating being easy to probe but bar style generally needs fine tip probes.

Prosumer & Professional decks typically have hook-to and poll-style easy test points to solder to and are easily user accessible.

### Flat Bar Style


<img src="assets/images/Hardware-Guide/Flat-Bar-Style-TP-2-Sony-ILCE-6000-2023.03.18-12.40.19.jpg"  width="500" height="">

Floating Bar Style

<img src="assets/images/Hardware-Guide/Floating-Bar-Style-TP-Sony-ILCE-7RM3-2022.04.14-11.47.00-2.JPG"  width="500" height="">

### Poll Style


<img src="assets/images/Hardware-Guide/Poll-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.45.40.JPG"  width="500" height="">

### Loop Style

<img src="assets/images/Hardware-Guide/Loop-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.21.25.JPG"  width="500" height="">


### Pad Style 

<img src="assets/images/Hardware-Guide/Pad-Style-TP-2023.01.02_14.58.58.jpg"  width="500" height="">


## Types of RF Connectors 

## **Full-BNC**  

Is the best for fixed backports with a locking and reliable connector used in everything from 1960's communications gear to current-day cine cameras, this is the most preferred connector due to reliability.

<img src="assets/images/Cables-&-Connectors/BNC-Connector-Set.jpg"  width="400" height="200">

## **SMA** 

Is a flat external-sided, threaded locking connector found in almost all common consumer RF devices such as 4G/Handset radio units small and versatile for internal use not the most physically strong for external use.

**Note** 

RP stands for reversed polarity so the signal is on the ground and the ground is internal these pins are respectively also re-versed for these connectors.

<img src="assets/images/Cables-&-Connectors/SMA-Connectors-Set.jpg"  width="400" height="400">

## **SMB** 

Is the lesser-known sibling of SMA but it's a tighter than TS-9 style non-locking connector.

<img src="assets/images/Cables-&-Connectors/SMB-Connectors-Set.png"  width="500" height="400">

## **Micro-BNC** 

Also called DIN 1.0/2.3 Is the smallest locking knock-safe connector seen on portable equipment like PCIe cards and field recorders (Reference Part Number: 45K201-400L5)

<img src="assets/images/Cables-&-Connectors/BNC-Connectors-Set.jpg"  width="500" height="300">

## DuPont Connector "Header Pins"

These are the most widely known connector technically called a 2.54mm Header Pin these are used for kid's kits to diagnostic test points or low-power/data connectors for computer hardware such as fans or Molex power, these normally use 26AGW wire.

<img src="assets/images/Cables-&-Connectors/DuPont-Connectors-Set.jpg"  width="" height="">
















# Step 02: Using a capacitor to buffer & limit signal draw

**NOTE!** The Negative leg is always the shorter of the two which makes it easy to visually identify.

(If both are even then this is a non-polarised cap and does not matter)

You can test your test points with a 10-sec capture at this point with no displays connected via probes.

Once your test points have been located depending on your available space you will most likely want to line up your 3.3-100uf range capacitor to the test point holding it down with tweezers or via tape/hot glue.

For polymer and ceramic capacitors, these are not polarised so which of the 2 legs are used does not matter, for electrolytic capacitors the negative leg goes into the test point and the positive to your cable.

Take your soldering iron that's heated to 280-340°C

Lay your capacitor next to for bar style or wrap half around for poll style

# Step 03: Preparing your cable & Planning your route

There are 2 standardised cable types.

![Cables](assets/images/Hardware-Guide/RG316&RG178-Sony-ILCE-7RM3-2022.10.12-19.12.22.JPG)

**Top** - RG316 cable this is used on most 50ohm pre-made cables.

**Bottom** - RG178 cable is slightly smaller.

**Both** have practically the same performance in terms of RF signal at 50cm.

Measure with 5-10cm of slack your cable run from your test point to where you would like to mount your BNC on your unit normally this is at the back and or next to the normal audio and video output ports.

1.  Prepare your iron at 300°C keep it tinned until ready for use then clean off the solder.

2.  Measure about 3cm of cable length and mark it with a pen or your iron.

3.  Stripping your wire, use a pair of automatic wire strippers or your iron at 300-350°C the outer insulation layer will melt so you can rim around the outer cable then carefully pull it off with tweezers or fingers.

4.  Pull back the strained outer wire and twist it together.

The inner insulator is easier to pressure the cable with the tip of your iron against a surface like ceramic in a pulling motion and you will easily strip the insulation off, though

**NOTE!** without flux you may have insulation residue, automatic wire strippers are more suited for this task.

![Soldering-Insulation-Stripping](assets/images/Hardware-Guide/Soldering-Iron-Insualtion-Stripping-PINCEL.gif)

1.  Twist the inner wire strands and tap the end with a bit of solder, this stops the wire from fraying.

If a premade bulkhead is used you can solder the inner wire to a capacitor and then solder that to the board which can be helpful as you can hold the capacitor with tweezers or a finger.

### Properly Stripped Cable


<img src="assets/images/Hardware-Guide/RG178-Stripped-Sony-ILCE-7RM3-2023.01.10-10.48.47.jpg"  width="600" height="300">


### Then measure up to the BNC connector & solder it

<img src="assets/images/Hardware-Guide/RG178-BNC-Fitting-Sony-ILCE-6000-2022.10.09-16.16.13.JPG"  width="600" height="400">


1.  Clean and flow some fresh solder onto your Iron.

2.  To flow solder into the middle pin, add a small dab of flux into the middle pin hole.

3. Double back your cable if using RG178, holding the connector the cable inside the connector, then add some more solder to your Iron and gently press into the open end of the connector this will in 1-2 sec flow solder correctly.

4. Wipe excess flux off and insulate with hot glue and or heat shrink.

(Note will append a video later)

<img src="assets/images/Hardware-Guide/RG178-Soldered-BNC-Sony-ILCE-7RM3-2022.10.13-00.45.43.JPG"  width="600" height="">

## Always Insulate your connector

You can do this with heat-shrink but I just use hot glue once I know I have a good weld on the signal and ground solder joints as it's easy to mould but Sugru/Silicone is also handy for this task.













# Step 05 - Installing Your RF Tap

Using an easy example here, as the rackmount decks have removable Audio/Video cards.

line Up your capacitor to the test point bend the negative leg into a U then cut the excess off.

Tin your iron clean it, then tin again and flow some solder onto the iron while in contact with the leg and wire.

Once the capacitor is added then solder your cable to the positive end.

Run the outer shield to the ground or run a little extra cable for grounding.

![RF Tapped Video Board](assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150-Video-board-1-RF-Tapped-10uf-Sony-ILCE-7RM3-2022.10.12-22.06.06.JPG)

![VCR Example 1](assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.16.52.JPG)


## Hookup your capture device & Capture!

[Cables & Adapters List/Guide](https://github.com/happycube/cxadc-linux3/wiki/What-Cables-To-Use)

Use 50Ohm cables or a [direct doupler](https://www.aliexpress.com/item/32530974771.html?) for DdD.

For CX Cards use the Luma Pin with an [S-Video](https://github.com/happycube/cxadc-linux3/wiki/What-Cables-To-Use) breakout cable.

![CX-White](assets/images/Hardware/CX-White-Sony-ILCE-7RM3-2023.02.02-10.48.18.PNG)

![DdD-Direct](assets/images/Hardware/DdD-Sony-ILCE-7RM3-2023.02.02-10.26.22.PNG)

# Page End 

Next Page [The RF Capture Guide](https://github.com/oyvindln/vhs-decode/wiki/RF-Capture-Guide)
