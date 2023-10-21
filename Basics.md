# Understanding

To understand FM RF capture and decoding and why its the last capture method you need to understand 4 things 

- FM Encoding
- Nyquist Sampling
- Analog to Digital Converters
- FM Decoding

Video signals such as composite or "baseband" are modulated to save bandwidth, then in bursts or lines of signal saved to strips of tape this is the basic concept of FM Encoding to a physical medium.

FM signals have a range of frequency's and a limit in size relative to the information stored this is why VHS for example can be compressed so much its only 8mhz of total bandwidth so sampling it only requires 16msps, although like anything there is a range of tolerance so we will use 20msps or 10mhz of sampling bandwidth for example.

Nyquist Sampling in simple terms is 2:1 sampling or 2msps per every 1mhz of information this is called minimum sampling ware as 4msps for every 1mhz is could be called 2 times oversampling.

FM Decoding is the process of de-coding the encoding used to store the original signals back to a baseband composite signal which can then be converted with ease to standard YUV or RGB digital video files.

