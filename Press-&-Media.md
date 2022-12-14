# Contact 

Hello, my name is Harry Munday, I'm the lead documentation writer for questions email harry@opcomedia.com or reach out to TheRealHarrypm#1667 on Discord, I am UK based but not always on GMT standard time.

# Who is this document for and why?

This document is being made after recent publications due to, a lack of proper fact-checking, and usage of out-of-date examples which are not representative of the current state and so on.

In any media publication, it should be stated that this is not just 1 project it's 1 final yet accessible media-preserving method with a community of projects working together to standardise and improve on the preservation and archival of analogue media affordably and effectively.

The concept is capturing the RF of original unprocessed signals, preserving and processing them in digital files. 

The projects are LD-Decode, VHS-Decode, CVBS-Decode, HiFi-Decode & TBC-To-Analouge-FL2K.

The projects are all under the DomesDay86 community with members sharing code, and sample data collectively assisting and advancing each other.

# Summary

VHS-Decode provides a de-modulation toolset, with the LD-Tools suite and time base correction code being shared with LD-Decode.

Software decoding levels the digitising playing field, in 2 clear ways easy 1:1 archival of original signal information, and a world-leading software digital time base corrector all while being 100% open source.

Currently, the time base correction code beats Panasonic and JVC's TBC cards built into their prosumer and professional VCR's, consumer "DVD Player Passthough TBCs" such as but not limited to the DMR-ES10 and ES15 from Pansonic, dedicated external units such as the FORA-310P, DataVideo TBC-1000/3000.

Decode does not just beat dedicated units, it has now surpassed on-chip modern solutions in most cases mainly referring to the current generation Analogue Devices ADV7842 based digitisation systems made by AJA/BlackMagic/Magewell/EnsembleDesigns in SDI/USB/PCIe devices.

The biggest advantage of the software is handling damaged tape, and correcting errors without dropping frames of information if there is information picked up by the heads it's there.

However, while the time base correction is world-leading, the filtering and de-modulation are not perfect nor cover every format and signal type.

SVHS & VHS in the SP/LP/ED is fully supported. HiFi decode is also supported.

Umatic has stable support.

BetaMax is supported, but filtering is not quite up to par with VHS.

Video8/High8 or 8mm Sony, Are supported fully by HiFi Decode, Lumanace decoding is supported for video.

# The workflow is 3 simple parts

* RF Capture

* RF Decoding

* Media Archival

# RF Capture

RF Capture in layman's terms is directly copying the stored electrical signal values on the tape or other analogue media such as the LaserDisc this is a modulated radio frequency signal and can be 2:1 or higher ratio sampled to be preserved. 

This process is hardware agnostic and finished in terms of the standardised acquisition, any real-time SDR or digital oscilloscope can be used with any mentioned formats if it correctly covers the 250khz to 14mhz range with enough bandwidth generally this is 20mhz or more for tapes and for LaserDisc.

Currently, we have the [CX Card](https://github.com/happycube/cxadc-linux3#where-to-find-current-pcie-1x-cx2388x-cards--notes) a PCIe 1x computer add-in card White version we standardised it to the pcie version due to noise performance and ease of modification.

And the [DomesDayDuplicator](https://github.com/harrypm/DomesdayDuplicator) which is a USB 3.0 capture device that works on Windows/Linux/MacOS.

# RF Media Decoding

Video RF decoding is the process of de-modulating and time base correcting the captured signal, giving you a fully corrected and signal-compliant composite baseband (non-modulated) video signal in the aptly named .TBC format tape has 2 files one for Lumanace and one for Chrominance or black/white image data and colour data in layman's terms.

The TBC files can be easily converted into a digital video file for further software processing or with a DAC (Digital To Analogue Converter) like the common FL2K based USB 3.0 adapters be played back to analogue S-Video or Composite for viewing on your analogue CRT/Projector or even back to tape!

Inside the TBC is a full-frame signal area that is visually available, unlike conventional systems you get not just the video picture content or ''active picture area'' but information like **Closed Captions (CC) Teletext subtitling or production signals like Timecode or VITS testing signals are easily inspected or translated.**

HiFi Decoding is just de-modulation and noise filtering then a .wav FLAC or PCM standard audio file is created this is a 1 command process after RF capture is very simple then the file can be muxed with the decoded video after with FFMPEG.

# Media Archival & Preservation

Unlike film (celluloid) analogue video is electrical signals with them stored on magnetic videotape, over years they degrade very badly in some cases, thanks to low-cost ADCs we can preserve this signal correctly today, then store it on LTO Tape or Sony Optical Disc for commercial scale or M-Disc for consumers and less not forget formats like and GlassMasterDisc for historical libraries and re-production runs.

Decoders only cost around 1GB of space with dependencies, RF for formats like VHS can be compressed down to under 25GB an hour with zero information loss the source media and the ability to read it are preserved together.