# 02 BER simulation: BPSK, QPSK, 16-QAM (Intermediate, Communications)

Monte-Carlo simulation of bit error rate over an AWGN channel with 2 million bits per point, compared with the theoretical curves.

![results](results.png)

- **BPSK and QPSK** have identical BER versus Eb/N0, as theory predicts (Gray-coded QPSK is two independent BPSK streams).
- **16-QAM** needs roughly 4 dB more Eb/N0 than BPSK for the same BER in return for 4x the bit rate per symbol. At 6 dB, the simulation gives 2.80e-02 vs 2.8e-02 from the theory.
- Theory used: BPSK/QPSK `0.5*erfc(sqrt(Eb/N0))` and Gray 16-QAM `(3/8)*erfc(sqrt(0.4*Eb/N0))` (a standard approximation, tight at moderate SNR).

Run: `python main.py` (takes a few seconds)

## Install
```bash
pip install -r requirements.txt
```

## Author
Sree Kalyani Manojnya, ECE with Data Science, SRM. See also [HeartGuard Edge](https://github.com/sreekalyanimanojnya/Heartguard-edge) and [modulation-classifier](https://github.com/sreekalyanimanojnya/modulation-classifier).
