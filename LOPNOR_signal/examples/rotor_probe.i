rotor_probe .................................... Case name (base name of all output files)
#================ section general ================
./rotor_probe.dat .............................. Input signal file: text/csv (time, pressure) or .wav [none: analytical wave]
./results_rotor/ ............................... Output directory
1 .............................................. First row of the data file to read
-1 ............................................. Last row to read [-1: end of file]
1 .............................................. Time column [0: no time column, use sampling rate]
2 .............................................. Pressure column
-1 ............................................. Sampling rate [Hz], only used if time column = 0
1.0 ............................................ Factor converting the data to Pa
94 ............................................. Full-scale level of .wav input [dB SPL] (94: 1.0 = 1 Pa)
0 .............................................. Also write *_spec.dat files with headers [0: no, 1: yes]
#================ section fft ================
1 .............................................. Write fft_<case>.dat [0: no, 1: yes]
4096 ........................................... Samples per window (2^k)
0 .............................................. Window length [s] (0: use N)
0 .............................................. Time step of the window [s] (0: sample dt)
0.5 ............................................ Window shift ratio [0: single window; 0.5: 50% overlap]
HANN ........................................... Window [HANN, HAMM, BLACKMAN, BARTLETT, WELCH, TRIANGULAR, RECTANGULAR]
peak ........................................... Averaging of the plain FFT [peak, variance]
1 .............................................. Subtract the signal mean [0: no, 1: yes]
0 .............................................. Subtract the mean of every window [0: no, 1: yes]
0 .............................................. DFT instead of FFT [0: no, 1: yes]
#================ section psd ================
1 .............................................. Compute the spectral density [0: no, 1: yes]
density ........................................ Spectrum type [density: Pa^2/Hz, power: Pa^2]
DEFAULT ........................................ Output file [DEFAULT: psd_<case>.dat]
#================ section spl ================
1 .............................................. Compute the narrow-band SPL [0: no, 1: yes]
2e-5 ........................................... Reference pressure [Pa]
DEFAULT ........................................ Output file [DEFAULT: SPL_<case>.dat]
#================ section spectrogram ================
1 .............................................. Compute the spectrogram [0: no, 1: yes]
4096 ........................................... Samples per window (2^k)
0.75 ........................................... Window overlap [0 - 0.95]
HANN ........................................... Window [HANN, HAMM, BLACKMAN, BARTLETT, WELCH, TRIANGULAR, RECTANGULAR]
spl ............................................ Level [spl: dB per bin, psd: dB/Hz]
Z .............................................. Frequency weighting [Z, A]
-20 ............................................ Lowest level written [dB]
3000 ........................................... Highest frequency written [Hz] [-1: Nyquist]
DEFAULT ........................................ Output file [DEFAULT: <case>_spectrogram.dat]
#================ section sqm ================
1 .............................................. Compute sound quality metrics [0: no, 1: yes]
-1 ............................................. Analysis start time [s] [-1: signal start]
-1 ............................................. Analysis end time [s] [-1: signal end]
1 .............................................. Remove the static pressure (mean) [0: no, 1: yes]
3.0 ............................................ Repeat a periodic signal to this duration [s] [0: off]
0.5 ............................................ Start transient excluded from the statistics [s]
1 .............................................. Write *_sqm_timeseries.dat and *_pa_timeseries.dat [0: no, 1: yes]
0 .............................................. Write *_specific_loudness.dat [0: no, 1: yes]
#================ section loudness ================
1 .............................................. Loudness ISO 532-1 [0: no, 1: yes]
free ........................................... Sound field [free, diffuse]
1 .............................................. Also stationary loudness (ISO 532-1 method 1) [0: no, 1: yes]
#================ section sharpness ================
1 .............................................. Sharpness DIN 45692 [0: no, 1: yes]
DIN45692 ....................................... Weighting [DIN45692, aures, bismarck]
0.11 ........................................... DIN 45692 constant k [0.105 - 0.115]
#================ section roughness ================
1 .............................................. Roughness Daniel & Weber 1997 [0: no, 1: yes]
0.2 ............................................ Window length [s]
0.5 ............................................ Window overlap [-]
1.006197 ....................................... Roughness of the reference signal with cal = 0.25 [asper]
0.25 ........................................... Calibration constant
#================ section fluctuation strength ================
1 .............................................. Fluctuation strength Osses et al. 2016 [0: no, 1: yes]
auto ........................................... Method [auto, stationary, time_varying]
2.0 ............................................ Window length [s]
0.9 ............................................ Window overlap [-]
50 ............................................. Cosine ramp of every frame [ms]
4096 ........................................... Order of the outer/middle ear FIR filter
fluctuationstrength_osses2016 .................. Ear transmission [fluctuationstrength_osses2016, fastl2007]
0.4980 ......................................... Calibration constant
1.0 ............................................ Exponent of g(z)
1.7 ............................................ Exponent of the modulation depth
1.7 ............................................ Exponent of the cross-correlation
#================ section tonality ================
1 .............................................. Tonality Aures 1985 [0: no, 1: yes]
0.25 ........................................... Window length [s]
0.5 ............................................ Window overlap [-]
20 ............................................. Lowest tone frequency [Hz]
5000 ........................................... Highest tone frequency [Hz]
7 .............................................. Prominence of a tonal component [dB]
1.1055 ......................................... Calibration constant
#================ section annoyance ================
1 .............................................. Psychoacoustic annoyance [0: no, 1: yes]
0 .............................................. Time skip for K5 [s]
1.75 ........................................... Zwicker/Widmann: sharpness threshold [acum]
0.25 ........................................... Zwicker/Widmann: sharpness weighting factor
2.18 ........................................... Zwicker/Widmann: wfr coefficient
0.4 ............................................ Zwicker/Widmann: wfr loudness exponent
0.4 ............................................ Zwicker/Widmann: fluctuation strength weight
0.6 ............................................ Zwicker/Widmann: roughness weight
-0.16 .......................................... More 2010: gamma0
11.48 .......................................... More 2010: gamma1
0.84 ........................................... More 2010: gamma2
1.25 ........................................... More 2010: gamma3
0.29 ........................................... More 2010: gamma4
5.49 ........................................... More 2010: gamma5
0.52 ........................................... Di et al. 2016: alpha
6.41 ........................................... Di et al. 2016: beta
#================ section audio ================
1 .............................................. Write <case>_audio.wav [0: no, 1: yes]
48000 .......................................... Sampling rate [Hz]
16 ............................................. Bit depth [16, 24, 32 (float)]
peak ........................................... Normalisation [peak, calibrated]
-1 ............................................. Peak level for peak normalisation [dBFS]
120 ............................................ Full scale for calibrated normalisation [dB SPL]
5 .............................................. Repeat a periodic signal to this duration [s] [0: off]
20 ............................................. Fade in/out [ms]
1 .............................................. Remove the static pressure (mean) [0: no, 1: yes]
1 .............................................. Write <case>_audio_calibrated.wav, 1.0 = 1 Pa [0: no, 1: yes]
DEFAULT ........................................ Output file [DEFAULT: <case>_audio.wav]
#================ section wave ================
sine ........................................... Analytical signal (input file = none) [sine, cosine, gaussian]
0. ............................................. Start time [s]
10 ............................................. Number of periods (if end time < 0)
-1 ............................................. End time [s] [-1: use number of periods]
4096 ........................................... Number of time steps
100. ........................................... Sine/cosine frequency [Hz]
1. ............................................. Sine/cosine amplitude [Pa]
0. ............................................. Sine/cosine offset [Pa]
0. ............................................. Sine/cosine phase [rad]
1. ............................................. Gaussian amplitude [Pa]
1. ............................................. Gaussian exponent factor [1/s^2]
