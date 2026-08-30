# Summary 

- HSDAOH - High Speed Data Acquisition over HDMI

This is a hacky yet reliable high-bandwidth method of packing digital data over HDMI to affordable MS2130 and MS2131 based "U3" capture cards, as these can allow access to the whole signal frame and do locked modes all in YUV2 lossless. 

Much like the PCM data tapes of old, but with bigger numbers this allows any system with a USB 3.0 port to use high bandwidth ADC platforms outputting an HSDAOH compatible stream to take the data and save it, unpack it and real-time FLAC compress it.


# Usage & Capture 


Capture from the standard hsdaoh branch or the misrc version is fairly simple it's all supported under [MISRC GUI](https://github.com/harrypm/MISRC-GUI) making it simple and uniform across all hardware options for both GUI and CLI use.

<img width="" height="" alt="image" src="https://github.com/harrypm/MISRC-GUI/raw/main/assets/images/MISRC_GUI_Window_Main_Current.png" />


# Hardware In-Use 


## MISRC - Multi Input Simultaneous RF Capture

[MISRC Repo](https://github.com/Stefan-Olt/MISRC)

<img width="" height="" alt="image" src="https://github.com/Stefan-Olt/MISRC/raw/main/assets/hardware-images/MISRC_V1.5_Tang_Nano_20k_Sony_ILCE-7RM3_2024.10.21_03.14.08-Small.png" />

Today the main production implementation is the MISRC platform, originally based around the FX3 like the DdD, thanks to cheep FPGAs such as the Tang Nano 20k it became the successor to the legacy DdD with the release of the V1.5a version. 

MISRC V2.5 improved it to include 4ch of audio inputs an refined FM RF Archival platform. 


## Sev's implimentation 


[RP2350B Dual ADC + Dual PCM](https://github.com/Sev5000/RP2350B_DualADC_DualPCM)

An more DIY but total BOM affordable option is this board, however with the downsides of using off-shelf ADCs these may go away from the market or become more costly in the future, and also have a major flaw of limited control.

<img width="" height="" alt="image" src="https://github.com/Sev5000/RP2350B_DualADC_DualPCM/raw/main/DualADC.webp?raw=true" />




# Page End 