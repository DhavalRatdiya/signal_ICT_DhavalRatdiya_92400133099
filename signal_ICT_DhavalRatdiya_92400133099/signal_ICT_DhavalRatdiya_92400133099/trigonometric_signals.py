import numpy as np 


import matplotlib.pyplot as plt

def sinewave(A,f,phi,t):
    signal=A*np.sin(2*np.pi*f*t+phi)
    plt.plot(t,signal)
    plt.title("sine wave")
    plt.xlabel("**TIME**")
    plt.ylabel("AMPLITUDE")
    plt.grid()
    plt.show()
    return signal

def cosinewave(A,f,phi,t):
    signal=A*np.sin(2*np.pi*f*t+phi)
    plt.plot(t,signal)
    plt.title("cosine wave")
    plt.xlabel("**TIME--")
    plt.ylabel("AMPLITUDE")
    plt.grid()
    plt.show()
    return signal




def exponentialsignal(A,a,t):
    signal=A*np.exp(a*t)
    plt.plot(t,signal)
    plt.title("expexponential signal")
    plt.xlabel("**TIME**")
    plt.ylabel("AMPLITUDE")
    plt.grid()
    plt.show()
    return signal
