# (S)VHS PAL

* Sony SLV-SE60 - oyvindln, used with scope probe, worked well with both cxadc and ddd

* JVC HR-J658 - oyvindln, signal too low for cxadc, doable with ddd, but not sure if the signal was strong enough for good chroma decoding (need to re-test with ddd, may have used probe in 10x mode

* Philips VR900, Hitachi VT-MX730EVPS, VT-MX905EVPS (newer Philips turbo drive decks, not actually Hitachi!)- oyvindln, didn't test, but found that these and related don't have an easily accessible rf test point when servicing (these are made by Philips not Hitachi I think)

* Panasonic NV-F77 - oyvindln, captured fine with scope probe + ddd from both rf c and rf y outputs (not sure which is best), cxadc not tested.

* JVC HR-J681 - oyvindln, captured fine with scope probe + ddd from pb fm, though signal seemed a bit weaker than from e.g Sony and F77.

* JVC HR-XVS20 - oyvindln, captured ok with scope probe + ddd from pb fm, though signal seemed even weaker than on 681, maybe a bit too much.

* Nokia VCR3715, Luxor VCR4704 (Sanyo) - oyvindln, captured ok with scope probe + ddd from pb fm on head amp, though the decks had some power supply issues so can't fully test.

* Panasonic NV-SD200 - oyvindln, captured ok with scope probe + ddd from pb fm on main board, but got some slight interference (Probably due to me connecting to ground to far away, should presumably be fine otherwise).

* Panasonic AG-5700 - oyvindln, captured ok with scope probe + ddd from env TP on top board, at back on hinge side (Gives RF C out from head amp + 0.1 uf cap)

* Panasonic NV-HS950 - harrypm, Initial capture tests seem to be okay with direct head amp board RF-C tap to BNC to 100cm 50ohm RG174 cable required higher gain on CX Blue type card, new testing will be done with the AD605 amp and on other RF-C tap points available. - December 2021

(Panasonic NV-HS950 Update 2022 after inspecting the amp unit the solder joints on the white connector to the head assembly were cracked upon reviewing initial photos this started before the unit was modified, this was fixed via tap solder-reflow this should be a point of checking for bad or broken solder joints also Pin 11 tapping with the DDD did not work, TBC ENV (TL3001) needs a cap tested with 100uf cap SVHS minimum needs a 10uf cap or signal loss occurs)

* Panasonic NV-HD630 - zcooger, cxadc card, RG68 cabling used, electrolytic caps in-line 4.7uf stable captures obtained.

* Bush VCR925NSIL - Harrypm, DdD 1x Probe No issues, Test points to 50Ohm RG316 to BNC Bulkhead, Test Points are easy to access and plenty of space for 3 Bulkheads next to A/V connections but required a 100uf electrolytic capacitor for stable RF capture.

* Panasonic AG-5260 - Harrypm, ENV Test point (top board) needs 10uf Cap, HiFi RF is just called ENV at the back slightly confusing just take note, Note very stable transport and tracking with clean freeze frame and fast-forward playback decodes fine if tracking is adjusted correctly. 

* Panasonic AG-7650 - Harrypm, Testing to be done. (notation)

# (S)VHS NTSC

# BetaMax PAL 

* Sanyo VTC5000 - Harrypm, DdD 1x Probe to ENV test point (first pin to the left of shielded PCB) 2.02 Gain initial tests decoded fine, however dropouts with PVM connected requires capacitor in-line for real-time conventional alongside for audio/reference used 100uf without issue.

More information is needed.

# Of Interest - harrypm

World Wide Multi-Region Players
