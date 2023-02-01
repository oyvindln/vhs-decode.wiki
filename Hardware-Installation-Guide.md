This guide is from the dedicated VCR perspective a guide on tapping and modifying camcorders for Video8/High8 will be added later.

First please look at [The Tap list Example VCR's](004-The-Tap-List) and see if your VCR or similar has been added to the list or just want real-world visual examples as ware and how your RF output is placed on your own VCR is up to you we just set the best practices and document it.

### If YOU have a Sony VCR It can be a plug-and-play hookup [Example](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List#sony-slv-677hf)

## Helpful Videos for Absolute Beginners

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

Optional but worth it for anything related to electronics work

* Automatic Wire Strippers ([Stanley Fatmax](https://www.amazon.co.uk/dp/B00CD24EAK/) or equivalent quality)
* A Basic True RMS Digital Multi Meter (DMM)

Modern Combo DMMs like the [OWON HDS2102S](https://www.aliexpress.com/item/1005003764438360.html) are a Digital Multimeter, Ossiliscope & a Waveform/Tone Generator in one unit.

## Building a Soldering Kit 

* 60/40 Leaded Solder (Lead-free works too)
* Flux [MG Chemicals 8341](https://www.google.co.uk/search?q=MG+Chemicals+8341) 50ml jar recommended
* [Metal Soldering Wireball Cleaner](https://www.aliexpress.com/item/1005001728288287.html)
* [Solder Wicking](https://www.aliexpress.com/item/4000223420439.html) - Generic or SuperWick/GootWick
* [More TS100 Type Tips](https://www.aliexpress.com/item/1005004444193347.html) - PINCEL
* [More 900M Type Tips](https://www.aliexpress.com/item/1005003707336091.html) - RHAEGON

## Parts for RF Tap

[What tools do I need?](https://github.com/oyvindln/vhs-decode/wiki/Hardware-Installation-Guide)

* 2-4x 50ohm BNC connector, normally a [premade bulkhead](https://www.aliexpress.com/item/4000981154513.html), or [solderable thread mounted](https://www.aliexpress.com/item/4000639816847.html).
* 50-100cm of [RG316](https://www.aliexpress.com/item/32726071013.html) or [RG178](https://www.aliexpress.com/item/32879341402.html) 50 ohm coaxial cable.
* 10uf Capacitors [standard assorment](https://www.aliexpress.com/item/1005003276169319.html?) or audio grade like Nichicon if you like.

### Connection Cables

* [Direct BNC to BNC](https://www.aliexpress.com/item/32530974771.html?)
* [50Ohm BNC to BNC Cable](https://www.aliexpress.com/item/1005004558208116.html?)
* [S-Video to BNC](https://www.aliexpress.com/item/1005003333398231.html)

On CX White Cards you use the S-Video Luma pin for the RF input, but a BNC can be easily added.

## Notes

**Note** Having a 3rd arm holder with at least 2 metal clips is very helpful to hold connectors and the cable steady while soldering.

**Note** The RHAEGON iron generally comes in a kit with basic flux, cleaning spouge, 2 ESD tweezers and a roll of 240c melting point lead free solder, ware as the PINCEL can run off USB-C PD or DC power and tips can be hot swapped on the fly.

**Note** A clean & tinned soldering tip is a happy long lasting tip. 

**Note** The In-line capacitor method is generally a coverall at the 10uf mark, 3.3uf-100uf range work fine but 10uf was standardised as its widely available and has worked perfectly with several VHS/SVHS/Betamax decks.

## Optional but very helpful:  

[BNC Algator](https://www.aliexpress.com/item/4000026701711.html?) / [BNC Hook](https://www.aliexpress.com/item/33061527421.html?) / [BNC Standard](https://www.aliexpress.com/item/1005003950007418.html?)

[BNC Banana](https://www.aliexpress.com/item/4000068675886.html?) + [Banana Pin Probes](https://www.aliexpress.com/item/1005001626256474.html?)

For decks with pin-header test points (Sony/Sanyo) You can also use [Dupont to Female BNC](https://www.amazon.com/dp/B09VB9TS89/) & [Dupont Male BNC](https://www.amazon.com/dp/B09VBC7611/) adapters.

BNC probes can be used for a solderless hook-up, but may not have as a reliable signal or be as user convenient as they are more suited for testing but better than nothing if soldering is not physically possible.

## Cleaning Supplies

* 99.9% IPA (Isopropanol/Rubbing alcohol)

* Paper & Lint free nail wipes

* Cotton Buds (Q-Tips)

For initial board cleaning and removal of dust and other surface contaminants also recommended is:

* WD40 Electronics Cleaner

* Assortment of Brushes

## Maintenance Supplies

* Wet Wipes & Paper Towels

* Nail Wipes (Dry) & Printer Paper (VCR head/track & soldering cleaning)

* White Lithium Grease (Metal Track Guides Only)

* WD40 Multipurpose Oil (Pinch Roller, Metal Bearings) 

* Super Lube® Multi-Purpose Synthetic Grease (PTFE) (Plastics, Belts, Cogs)

This is all you need for cleaning the head drum & VCR tracks boards and plastics.

**Note!** for Betamax players using only alcohol-wetted paper is recommended for head cleaning as they will catch easily on anything else.

# Step 00: Check the Model & Open the lid/top panel.

First, inspect your VCR before running a tape though, it is the best first action so you not only don't contaminant or break your tapes but your deck if not already serviced.

Check that tracks are lubricated, and rollers are all clean it does not hurt to give everything a once over with some IPA and cotton buds/pads.

Be careful to not touch the mains power supply area this can shock you and or kill you if you bridge the AC stage but generally, these have metal shielding and are isolated off to one side of the VCR.

Note here modifying an [IEC C14](https://www.aliexpress.com/item/32706948395.html?) fused socket into your deck [example](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List#bush-vcr925nsil-orion-made) this also allows you to add a proper ground to 2-pin decks and a removable power cord, this can be helpful for removing interference or adding a layer of safety to equipment.

Components that are involved:

Here is a £1 Coin & an AA Battery for size reference.

100uf 16v, 10uf 50v, 10uf 25v, - Electrolytic Capacitors (Caps)

BNC Mountable Plastic Solder-able, BNC Bulkhead Metal Pre-Made.

![Parts](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Caps-BNC-Sony-ILCE-6000-2022.10.10-15.35.12.JPG)

![Tools-1](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Tools-Sony-ILCE-7RM3-2022.10.12-20.11.38.JPG)

![Tools-2](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Rhaegon-RJ2090-Soldering-Kit-Sony-ILCE-6000-2022.12.26-13.35.59.jpg)

**Plastic back units** can be marked and then poked through and slowly rimmed into a round hole via soldering iron at 340°C be careful not to overdo it, and cut the excess off with cutters for a flush mounting of your connector.

**Metal Units** may require a 1/2-inch drill bit ideal for Bulkheads this is useful on decks like the MD/AG SVHS lines with blank or user-replaceable add-in module panels for external deck control.

# Step 01: First find your video RF and or HiFi test points:

This list is a work in progress based on service manuals and direct user experiences and may not include every possible name but covers the majority of VCR's.

**Note!:** Most decks will also have a composite test point which can be useful for adding a composite output on SCART-only decks.

**Note!:** If your VCR was serviced likely there are some pen marks on the board at these locations

## Test Point Names

**Video FM RF Signal:**

RF Y, RF C, RF Y+C, V RF, PB, PB.FM, V ENV, ENV, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE

**HiFi Audio FM Signal:**

HIFI, A.PB, A FM, Audio FM, A-Out, A ENV, HIFI Envelope
## Types of Test Points 

Test points vary in type generally all are through-hole.

Consumer Decks will have bar style and floating bar style test points with floating being easy to probe but bar style generally needs fine tip probes.

Prosumer & Professional decks typically have hook-to and poll-style easy test points easily user accessible.

Flat Bar Style

![Flat-Bar-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Flat-Bar-Style-TP-Sony-ILCE-7RM3-2022.04.03-16.16.16.JPG)

Floating Bar Style

![Floating-Bar-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Floating-Bar-Style-TP-Sony-ILCE-7RM3-2022.04.14-11.47.00-2.JPG)

Poll Style

![Poll-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Poll-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.45.40.JPG)

Loop Style

![Loop-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Loop-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.21.25.JPG)

# Step 02: Adding a simple signal buffer to your test points

**NOTE!** The Negative leg is always the shorter of the two which makes it easy to visually identify.

You can test your test points directly with a 10-sec capture at this point via probes or skip straight to a full installation.

Once your test points have been located depending on your available space you will most likely want to line up your 10-100uf range capacitor to the test point holding it down with tweezers or via tape/hot glue.

For polymer and ceramic capacitors, these are not polarised so which of the 2 legs are used does not matter, for electrolytic capacitors the negative leg goes into the test point and the positive to your cable.

Take your soldering iron that's heated to 280-340°C

Lay your capacitor next to for bar style or wrap half around for poll style

# Step 03: Preparing your cable

There are 2 standardised cable types.

![Cables](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG316&RG178-Sony-ILCE-7RM3-2022.10.12-19.12.22.JPG)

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

![Soldering-Insualtion-Stripping](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Soldering-Iron-Insualtion-Stripping-PINCEL.gif)

1.  Twist the inner wire strands and tap the end with a bit of solder, this stops the wire from fraying.

If a premade bulkhead is used you can solder the inner wire to a capacitor and then solder that to the board which can be helpful as you can hold the capacitor with tweezers or a finger.

If making your own cables from the ground up.

## Properly Stripped Cable 

![RG178-Stripped](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG178-Stripped-Sony-ILCE-7RM3-2023.01.10-10.48.47.jpg)

## Then measure up your write to the BNC connector:

![Cable-Fitting](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG178-BNC-Fitting-Sony-ILCE-6000-2022.10.09-16.16.13.JPG)

1.  Clean and flow some fresh solder onto your Iron. 

2.  To flow solder into the middle pin, add a small dab of flux into the middle pin hole.

3. Dubble back your cable if using RG178, holding the connector the cable inside the connector, then add some more solder to your Iron and gently press into the open end of the connector this will in 1-2 sec flow solder correctly. 

4. Wipe excess flux off and insulate with hot glue and or heat shrink.

(Note will append a video later)

![Cable-Soldering-BNC](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG178-Soldered-BNC-Sony-ILCE-7RM3-2022.10.13-00.45.43.JPG)

## VCR Routing Example Panasonic NV-HS950

![VCR Example 1](https://github.com/oyvindln/vhs-decode/wiki/assets/images/vhs/Pansonic-NV-HS950/Pansonic-NV-HS950-Sony-ILCE-6000-2022.10.11-23.16.52.JPG)

## VCR Routing Example Panasonic AG-7150

![VCR Example 2](https://github.com/oyvindln/vhs-decode/wiki/assets/images/vhs/Panasonic-AG-7150/Panasonic-AG-7150-RF-Tapped-Cable-Routing-Sony-ILCE-7RM3-2022.10.13-00.59.02.JPG)
