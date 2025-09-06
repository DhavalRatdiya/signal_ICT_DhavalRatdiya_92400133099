import numpy as np
import matplotlib.pyplot as plt


def timeshift(signal,k):
    shifted_signal = np.roll(signal,k)
    return shifted_signal

def timescale(signal,k):
    scale_signal = signal[::k]
    return scale_signal

def signaladdition(signal1 , signal2):
    return np.add(signal1, signal2)

def signalmultiplication(signal1 , signal2):
    return np.multiply(signal1 , signal2)