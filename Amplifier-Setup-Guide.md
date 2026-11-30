## Amplifier Setup Guide


Today all refined FM RF Archival setups are based around the [vhs-rf-amp-ada4857](https://gitlab.com/wolfre/vhs-rf-amp-ada4857) designed by Rene Wolf and is commonly called "ADA Amp" or just "ADA4857" amplifier in the community. 

This amplifier unlike off-shelf boards from AliExpress based around 3-5v, is instead using internal 12v to 36v power (9~18v range is fine as long as it's playback/standby stable output) from your VCR or VTR videotape decks thus allowing for direct in-unit installation, with a simple multimeter to find suitable voltage and using any common grounding point.

This is a fixed gain amplifier witch is ideal for FM RF applications and turn-key deployments.

You can order them via the [KoFi Store](https://ko-fi.com/s/757bc4adbd) which can be faster and supports the work, or via [PCBWay](https://www.pcbway.com/project/shareproject/ADA4857_Amplifyer_08b179d9.html) if you need to make 5-10 units and can wait awhile.

You will also want to get a [0805 Resistor Assortment Book](https://s.click.aliexpress.com/e/_Ddn4Yan).

> [!WARNING]
> You need to populate the input and gain resistors for your amplifier to work properly! 


> [!TIP]
> 1% / 5% / 10% / 20% - Tolerances of parts will use different codes, always have a 3/4 digit calculator website or app handy to double-check if your confused by values in a picture, and probe them with your multi-meter while non-soldered to be sure of there value.
> - [smdcalc](https://www.hobby-hour.com/electronics/smdcalc.php) / [kiloohm Info](https://kiloohm.info/smd4-resistor/3601)


## Visually Installed Examples


<img src="assets/images/Hardware-Guide/8MP_Small_JVC_ADA4857_Shielded_Sony_ILCE-7RM5_2026.06.22_20.21.14.jpg" width="400" height="">

> Installed inside a JVC with power run from a test point on the right side, using SMA to BNC bulkheads. 


<img src="assets/images/Hardware-Guide/8MP_Small_Panasonic_ADA4857_Exposed_Sony_ILCE-7RM5_2026.04.23_12.52.08.jpg" width="400" height="">

> Exposed outside an Panasonic AG4700 for adjustment before insulating (cardboard + normal tape + copper tape + normal tape) and tucking inside for daily use. 


## Soldering Advice & Tools 


As you will be dealing with an amplifier possibly mounted inside a VCR, soldering tweezers are a cheep but invaluable tool for removing and populating resistors without any damage. 

- [0805 1% Resistor Parts Book](https://s.click.aliexpress.com/e/_omMnJkJ)
- [SEQURE HT140 Portable (PD/DC) Tweezers](https://s.click.aliexpress.com/e/_EISY0em) / [Extra C210-IS Tips](https://s.click.aliexpress.com/e/_c4qzjhJ9)
- [YIHUA 938D Benchtop (AC Only) Tweezers](https://s.click.aliexpress.com/e/_olmYYMx) / [Extra Tips](https://s.click.aliexpress.com/e/_c3f5YfTd)
[M35 Clear Flux (Mechanic)](https://s.click.aliexpress.com/e/_oC65Tpf)

- 1-2x [SMA Male Type B to Pigtail pre-cut cable](https://s.click.aliexpress.com/e/_c38tshm3) (for direct test point to ADA4857 internally)


1. Apply a large amount of tacky style flux on each set of pads.
2. Pre-tin the pads with a light amount of fresh solder.
3. Ensure power is off and or amplifier is disconnected while soldering parts.
4. Clean off with 99.9% IPA once finished, you can be optionally conformal coat the pads once you are 100% happy with the setup of the amplifier or encase it.

https://github.com/user-attachments/assets/157ea590-ca6b-4452-9839-b87a33814737


# Setting up the AD4857 amplifier 


<img src="assets/images/Hardware/ADA4857-Amplifier-Breakdown-v1.png" width="600" height="">

> [!NOTE]
> The Input impedance resistors are 2 for each path with each path using 2 resistors of the same value. 


There are three parts to this process:

- `find DC 11~18v power`
- `finding your input termination`
- `finding your gain level`


## Find Power


Almost all VCR/VRT systems will have a 3/5/12/36v DC power rails, normally these are all exposed on test points directly after the AC --> DC transformer stage so you will have test points at one end of the power supply 

First get a multimeter a [basic unit](https://s.click.aliexpress.com/e/_c429fNqf) + decent [probes](https://s.click.aliexpress.com/e/_c30JF4mb) will do but a [more advanced](https://s.click.aliexpress.com/e/_DewP2ef) unit can do more if you want an AIO device like the OWON. 

If you only have 5-8.4v such as on camcorder style systems like portable 8mm players you may wish to use a [buck boost module](https://s.click.aliexpress.com/e/_c4ltdtWL) to regulate to a flat 12v. 

1. Set multi-meter to DC
2. Place Black/negative probe on some shielding/conductive ground point.
3. Go though your test points and note down the ones at 11~36v and pick a suitable one and mark it with a marker pen.
4. Solder an red wire or JST wire lead to the test point you have selected. 

If you have a linear power supply it will be fairly clean power, if you are worried about the power from a modern (90s onwards) switch mode power supply then use a hobbyist 12v 6ah lead acid battery with a switch, it will last days of capture with the mA power draw of the amplifiers.


## Setting Input Resistors


This is done via soldering 2x 0805 Size Resistors.

R11 / R12 - Input Path A

R21 / R22 - Input Path B

These are two identical paths, so pick either or for video/hifi RF feeds and note down which. 

Start with a value such as 30kOhm or 50KOhm on the high side or a value such as 10kOhm / 15kOhm depending on your devices initial resistor used on its RF-C/HiFi RF paths going to the test point, you can visually find this or find this in the service manual, it will be directly on the path of signal output from the head amplifier IC. 

However each VCR/VTR/Camcorder will have a expected sightly different variation of initial output level and final ideal impedance will be 5~10% relative to identical or similar models with common hardware internally.

Measuring output impedance with a variable resistor pot or potentiometer with an digital store (DSO) oscilloscope is the most technically clinical way to do this.

Otherwise it's test look at the waveform of your test capture in OCEN audio, adjust up adjust down values wise until the waveform stops changing and a few seconds of decoding no longer changes the pictures noise profile significantly to notice visually in Y channel mode on ld-analyse.

Use two of the same value on the input path set of pads, there is two channels one for video RF and one for HiFi RF, you only use one for 8mm formats, and both channels are used for video for formats like BetaCam with independent Y & C RF tracks/test points.


## Setting Gain Resistors


R14 / R13 - Gain Setting Path A

R24 / R23 - Gain Setting Path B

This is done via soldering 2x 0805 resistors. Although R14/R24 in most common configurations we'll just be using the standard 560Ohm resistor.

The following different resistors changes the amplitude level according to the table below you will want to adjust one step up or one step down after verifying your waveform and/or VPP oscilloscope level, generally start with a middle value while adjusting your input impedance as the amplifier will not function without these pads populated.

---------

The simplfiyed below table lists Rf and Rin values, the mapping is as follows:

R14 & R24 normally are set to 560Ohm

- Path A
  - Rf = R14
  - Rin = R13

- Path B
  - Rf = R24
  - Rin = R23

| Rf (Ohms) | Rin (Ohms) | Gain | 
| --------- | ---------- | ---- | 
| 560       | 1000       | 1.6  | 
| 560       | 560        | 2.0  | 
| 560       | 270        | 3.0  | 
| 560       | 180        | 4.1  | 
| 560       | 150        | 4.7  | 
| 560       | 120        | 5.6  | 
| 560       | 100        | 6.6  | 
| 560       | 82         | 7.8  | 
| 560       | 68         | 9.2  | 
| 560       | 56         | 11.0 | 
| 560       | 47         | 12.9 | 
| 560       | 39         | 15.4 | 


# High Impedance Amplifier Input


Lick your signal, do not eat it whole. 

Is the simple concept when using amplifiers on a signal, to take enough of the input electrical signal to not disrupt (due to current draw) the head amplifier/tracking ICs but enough to get the most amount of information possible from said signal.

The benefits to a dedicated amplifier on a per-deck adjusted basis, is quite simple in practice it allows for ease of use with any ADC solution that may be used to capture the signals, without worrying about adjusting or modifying gain levels on the ADC's driver amplifier. 


# Finding A Decks Output Impedance


## Rough numbers


1. Find your service manual.
2. Take the value of the resistor in the path directly after the head amplifier IC or IC's for video RF and or HiFi RF. 
3. Then 10x or 20x that value is the rough guidance i.g if its 1500 or 1.5kohm you want to use 15kohm or 30kohm.  

15kohm for video & 20kohm for hifi is for example common on Panasonic decks, but every deck can be slightly diffrent but within a 5% or less margin of eachouther if in the same condition (good heads etc).


## Measure Device Output Impedance


You will need the following tools:

- Oscilloscope (Such as [Rigol DHO804](https://s.click.aliexpress.com/e/_DcYubW9) or [OWON HDS2202](https://s.click.aliexpress.com/e/_DBXVYJt))
- Multimeter [Basic](https://s.click.aliexpress.com/e/_oDDPr4R) or [Advanced](https://s.click.aliexpress.com/e/_DBXVYJt).
- [Test Point Tap or Direct Tap](Hardware-Installation-Guide) (either raw cable end or SMA/BNC connection works) of your desired player.
- Test tape of your media format. (Ideally EBU or SMPTE Colour bars)

-------------------

- 1x [10 kOhm Potentiometer/Trim Pot](https://s.click.aliexpress.com/e/_ol9e7jV)

<img src="assets/images/Hardware-Guide/10k_Pot_Sony_ILCE-6000_2024.12.28_13.16.27.jpg" width="300" height="">

- 1x [BNC T-connector](https://s.click.aliexpress.com/e/_opgGRA7) with 1 x BNC male, 2 x BNC female configuration.

<img src="assets/images/Hardware-Guide/T_Connector_Sony_ILCE-6000_2024.12.28_13.16.37.jpg" width="400" height="">

- 1x [BNC Hook Probe cable](https://s.click.aliexpress.com/e/_DDhV15p) (hook or crocodile/alligator clip) to connect to the middle (wiper) and any of the outer pins of the potentiometer.

<img src="assets/images/Hardware-Guide/10k_Pot_&_T-Connector_Sony_ILCE-6000_2024.12.28_13.16.16.jpg" width="400" height="">


## Setup


This is pretty much identical in usage across hardware (just via dials or mouse clicks for outer interfaces)

- [Great YouTube Video for analogue & digital scopes](https://www.youtube.com/watch?v=K0dGb_J05EQ)

With a digital store oscilloscope (DSO), you can easily measure and highly fine tune your amplifier based off the Peak-to-peak voltage (Vpp) levels information.

-------------

Connect the T-Connector to the Oscilloscope, on one end connect the RF line from your device, on the other connect your probe with a potentiometer hooked to it. 

Probe cable with the potentiometer to one end and your decks RF signal to the outer.

https://github.com/user-attachments/assets/68786c1d-a35b-48e7-9777-62c08e84c783

1) Start your tape, Ideally EBU or SMPTE colour bar test tape with 1khz sinewave tone HiFi audio.

2) Set the channel in the scope to AC mode, 50 - 200 mV division, and ~2.5 us time-division. (Trigger does not matter, just set to Auto or to 0 V)

3) If possible, add/enable the measurement of the peak to peak voltage of the input. 

4) Turn on the VCR and play any tape. Notice that the amplitude can vary by its own. Keep that in mind when observing the amplitude while turning the potentiometer during the next step.

5) Turn the potentiometer slowly to one direction to reduce its resistance. At some point, the amplitude of the waveform on the scope will decrease alongside the Vpp.

6) Stop and now turn the potentiometer the other direction until the amplitude is back to its normal value. You want to find that position on the potentiometer, exactly when the amplitude starts to decrease just a little tiny bit.

> [!NOTE]  
> The measured peak to peak voltage can also be used at this step, as the change in amplitude is also very clearly visible.

5) Disconnect the potentiometer from the setup without turning it. During that, you can double-check that the amplitude shown on the scope does not change.  

6) Measure the resistance of the potentiometer with your mulit-meater.

7) Multiply that by 10x or 20x and round to the nearest 0805 resistor value and solder that onto the path for your input signal. 


### Using the OWON DSO


Firstly install your amplifier in a manner of easy access and modification, install rough values, and play an SP tape.

1. Mode --> Oscilloscope Mode
2. Measure Range --> Measure --> ON
3. Add Del --> You can then enable PK-PK (peak to peak) auto measurements and others. 

To manually measure peak to peak of a fixed signal

3. Measure Range --> Cursor --> F2/F3 to select A/B and then use the UP / DOWN arrow keys to move the points.
4. The top (A) and bottom (B) points of the waveform should box in the signal
5. The AB readout is the combined "Peak to Peak" of the signal


https://github.com/user-attachments/assets/7bc5affb-0f41-4076-9edd-3666a61c982a


### Using the Rigol DHO800 series


1. Channel 1 --> Connect BNC (directly to test point)
2. Set Coupling to AC mode
3. Measurement Button --> Vpp
4. Set controls to 10.00ns via Vertical dial / 500mV/ via Horizontal dial

This should provide a clear view of an FM VHS video signal, if not simply adjust until you see a stable waveform populating the screen.

https://github.com/user-attachments/assets/ddebe766-dfd5-4f51-bac0-7e90e47b2912


## Blind/Manual Fine-Tuning


> [!NOTE]  
> This segment is for if you do not have any sort of ossiliscope with measurement functions.

- Look at the service manual (if you have it), and look for resistors around the signal path you tapped normally directly after the tracking and pre-amplification IC. 

Choose a value that is around 10x higher than the values you observe (e.g. 1.5k is around the signal path, go for a 15k Ohms resistor), but to be safe don't go below 1k Ohms.

You will need a good SP tape and a LP tape for sanity checking levels here any media will do but static picture i.g colour bars is ideal.

If you don't have the service manual you can just start high and dial down lower.

- Start with 20-40kOhm on the inputs (work down to 10kOhh if need be)

- Set your gain to 560/100Ohm or 6.6 and go up or down to make sure its in that 1.8vpp for CX Cards or 1.2vpp range for MISRC / HSDAOH devices.

- Start to decrease your input resistors in 1-5kohm steps.

- Stop at the point ware the waveform no longer changes size in [MISRC GUI](http://github.com/harrypm/MISRC-GUI) or in a audio DAW such as `ocen audio` or `adobe audition` the waveform should be centred but not filling the entire visualised space and or have flat top or bottom parts. 

Your decoded SNR value should also have a levelling off point visually speaking in ld-analyse, however if your heads are weak you will hit a ceiling SNR wise which may be lower than the potential of your media. 

It's best to have a good commercial or freshly recorded SP tape to figure out if there is a SNR ceiling you're hitting.


## Voltage Levels


Once you have your input stage setup, you need to choose the gain for each signal path.

To do that, observe the video and audio RF signal levels from your tap points when playing different tapes.

Different tapes will have different signal levels (test newer and older tapes, NTSC and PAL, etc).

Consulting the service manual for your player may also give you a good idea about the expected signal levels.

Based on this you now need to choose the values for R13 + R14 (path A) and R23 + R24 (path B).

Again every VCR or VRT is slightly different, but just for reference, the video levels could be somewhere around `100mVpp to 300mVpp`.

HiFi RF signal levels are usually higher than video levels, so maybe `500mVpp ~ 1000mVpp`.

You should also know what your target capture device needs as a good input range.

CX Cards seems to be fine with about 1.5Vpp (peak-to-peak).

So lets say you observe 0.5Vpp (500mVpp) of signal level and your device is a CX based capture card, so a target of 1.5Vpp is the goal but 0.2vpp difference is fine in most cases. 

This means we need 6x gain, here's why: from 0.5V to 1.5V is a 3x gain, but you also need to have 2x for the transmission line, 2 x 3 gives a gain of 6.

In doubt select the next lower gain to get more headroom on the ADC input.

> [!NOTE]  
> An configuration aimed at the CX Cards (8-bit) should work fine for the DdD (10-bit) or MISRC (12-bit) for example if the output impedance and internal amplifiers are set to low or passthough level.


# Page End

- [Hardware Installation Guide](Hardware-Installation-Guide)