This guide is from the dedicated VCR perspective a guide on tapping and modifying camcorders for Video8/High8 will be added later.

First please look at [The Tap list Example VCR's](004-The-Tap-List) and see if your VCR or similar has been added to the list or just want real-world visual examples as ware and how your RF output is placed on your own VCR is up to you we just set the best practices and document it.

## Helpful Videos for Absolute Beginners

[The NASA Standard of Soldering](https://www.youtube.com/watch?v=_RXugDd0xik)

[Beginner's Guide to Soldering Electronics](https://www.youtube.com/watch?v=M2Jf8cebwCs)

[Electrical Components Guide](https://www.youtube.com/watch?v=6Maq5IyHSuc)

How to use a Digital Multi Meter (DMM):

[Voltage Measurement & Basic Usage](https://www.youtube.com/watch?v=ZBbgiBU96mM)

[Current Measurement](https://www.youtube.com/watch?v=EVFkKBFJsZg)

[Resistance & Continuity](https://www.youtube.com/watch?v=InJhgwmj2So)

# Tooling & Equipment

You will need the following items:

* Philips & Flathead Standard Screwdrivers 

* Automatic Wire Strippers ([STANLEY FATMAX](https://www.amazon.co.uk/dp/B00CD24EAK/) or equivalent quality)
* A Soldering Iron the [PIENCL](https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron/) or [RHAEGON](https://www.rhaegontools.com/products/soldering-iron) both are cheap and effective with accurate digital temperature control.
* 60/40 Leaded Solder (Lead-free can work too)
* [Flux](https://www.google.co.uk/search?q=MG+Chemicals+8341) (MG Chemicals 8341 Is recommended)
* Metal Soldering Iron Tip Cleaner (A clean & tinned tip is a happy long lasting tip)
* Generic Solder Wicking (Its just braided copper) 
* Heat Shrink / Electrical Tape / Hot-Glue (These are for insulating cables and connections) 
* A 50ohm BNC connector, normally a [premade bulkhead](), or [thread mounted](https://www.aliexpress.com/item/4000639816847.html?).
* 50-100cm of [RG316](https://www.aliexpress.com/item/32726071013.html?) or [RG178](https://www.aliexpress.com/item/32879341402.html?) 50 ohm coaxial cable
* Generic Flush Side Cutters
* 10uf Capacitor [standard assorment](https://www.aliexpress.com/item/1005003276169319.html?) or audio grade.

**Note** Having a 3rd arm holder with at least 2 metal clips is very helpful to hold connectors and the cable steady while soldering.

**Note** The RHAEGON iron generally comes in a kit with basic flux, cleaning spouge, 2 ESD tweezers and a roll of 240c melting point lead-free solder, ware as the PINCEL can run off USB-C PD or DC power and tips can be hot swapped on the fly.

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

## Maintenance Supply's

* Wet Wipes & Paper Towels

* Nail Wipes (Dry) & Printer Paper (VCR head/track & soldering cleaning)

* White Lithium Grease (Metal Track Guides Only)

* WD40 Multipurpose Oil (Pinch Roller, Metal bearings) 

* Super Lube® Multi-Purpose Synthetic Grease (PTFE) (Plastics, Belts, Cogs)

This is all you need for cleaning the head drum & VCR tracks boards and plastics.

**Note!** for Betamax players using only alcohol-wetted paper is recommended for head cleaning as they will catch easily on anything else.

# Step 00: Check the Model & Open the lid/top panel.

First, inspect your VCR before running a tape though, it is the best first action so you not only don't contaminant or break your tapes but your deck if not already serviced.

Check that tracks are lubricated, and rollers are all clean it does not hurt to give everything a once over with some IPA and cotton buds/pads

Be careful to not touch the mains power supply area this can shock you and or kill you if you bridge the AC stage but generally, these have metal shielding and are isolated off to one side.

Note here modifying an [IEC C14](https://www.aliexpress.com/item/32706948395.html?) fused socket into your deck [example](https://github.com/oyvindln/vhs-decode/wiki/004-The-Tap-List#bush-vcr925nsil-orion-made) this also allows you to add a proper ground to 2-pin decks and a removable power cord, this can be helpful for removing interference or adding a layer of safety to equipment.

Components that are involved:

Here is a £1 Coin & an AA Battery for size reference.

100uf 16v, 10uf 50v, 10uf 25v, - Electrolytic Capacitors (Caps)

BNC Mountable Plastic Solder-able, BNC Bulkhead Metal Pre-Made.

![Parts](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Caps-BNC-Sony-ILCE-6000-2022.10.10-15.35.12.JPG)

![Tools-1](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Tools-Sony-ILCE-7RM3-2022.10.12-20.11.38.JPG)

**Plastic back units** can be marked and then poked through and slowly rimmed into a round hole via soldering iron at 340°C be careful not to overdo it, and cut the excess off with cutters for a flush mounting of your connector.

**Metal Units** may require a 1/2-inch drill bit ideal for Bulkheads this is useful on decks like the MD/AG SVHS lines with blank or user-replaceable add-in module panels for external deck control.

# Step 01: First find your video RF and or HiFi test points:

This list is a work in progress based on service manuals and direct user experiences and may not include every possible name but covers the majority of VCR's.

Video RF:

**RF Y, RF C, RF Y+C, V RF, PB, PB.FM, V ENV, ENV, ENVELOPE, VIDEO ENVE, VIDEO ENVELOPE**

HiFi RF:

**HIFI, A.PB, A FM, Audio FM, A-Out, A ENV, HIFI Envelope**

**Note!:** Most decks will also have a composite test point which can be useful for adding a composite output on SCART-only decks.

**Note!:** If your VCR was serviced likely there are some pen marks on the board at these locations

Test points vary in type generally all are through-hole.

Consumer Decks will have bar style and floating bar style test points with floating being easy to probe but bar style generally needs fine tip probes.

Prosumer & Professional decks typically have hook-to and poll style easy test points easily user accessible.

Flat Bar Style

![Flat-Bar-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Flat-Bar-Style-TP-Sony-ILCE-7RM3-2022.04.03-16.16.16.JPG)

Floating Bar Style

![Floating-Bar-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Floating-Bar-Style-TP-Sony-ILCE-7RM3-2022.04.14-11.47.00-2.JPG)

Poll Style

![Poll-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Poll-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.45.40.JPG)

Loop Style

![Loop-Style](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/Loop-Style-TP-Sony-ILCE-7RM3-2022.10.12-18.21.25.JPG)

# Step 02: Adding a simple signal buffer to your test points

**NOTE!** The Negative leg is always the shorter of the two witch makes it easy to visually identify.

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

01. Prepare your iron at 340°C keep it tinned until ready for use then clean off the solder.

02. Measure about 3cm of length and mark it with a pen or your iron.

03. Stripping your wire, use a pair of automatic wire strippers or your iron at 300-350°C the outer insulation layer will melt so you can rim around the outer cable then carefully pull it off with tweezers or fingers.

04. Pull back the strained outer wire and twist it together.

The inner insulator is easier to pressure the cable with the tip of your iron against a surface like ceramic in a pulling motion and you will easily strip the insulation off.

![Soldering-Insualtion-Stripping](https://user-images.githubusercontent.com/56382624/195954353-a5af48fc-8ac2-4b32-bb6f-17895b54f28b.gif)

05. Twist the inner wire strands and tap the end with a bit of solder, this stops the wire from fraying.

If a premade bulkhead is used you can solder the inner wire to a capacitor and then solder that to the board witch can be helpful as you can hold the capacitor with tweezers or a finger.

If making your own cables from the ground up.

Measure up your BNC to your wire.

![Cable-Fitting](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG178-BNC-Fitting-Sony-ILCE-6000-2022.10.09-16.16.13.JPG)

06. Either quickly flow solder into the middle pin, or add a small blob of flux into the middle pin hole.

(Note will append a video later)

![Cable-Soldering-BNC](https://github.com/oyvindln/vhs-decode/wiki/assets/images/Hardware-Guide/RG178-Soldered-BNC-Sony-ILCE-7RM3-2022.10.13-00.45.43.JPG)
