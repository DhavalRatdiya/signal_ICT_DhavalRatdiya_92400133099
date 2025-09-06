import numpy as np
import matplotlib.pyplot as plt
from signal_ICT_DhavalRatdiya_92400133099 import unitary_signals as us
from signal_ICT_DhavalRatdiya_92400133099 import trigonometric_signals as ts
from signal_ICT_DhavalRatdiya_92400133099 import operations as op

n = np.arange(-10,10,1)
t = np.linspace(0,1,1000)

unitstepsignal = us.unit_step(n)
unitimpulsesignal = us.unit_impulse(n)

sine = ts.sinewave(2,5,0,t)

shiftedsine = op.timeshift(sine, 50)
plt.plot(t,sine, label = "ORIGINAL SINE")
plt.plot(t,shiftedsine, label = "SINE +5")
plt.legend()
plt.title("TIME SHIFTED SINE")
plt.xlabel("time")
plt.ylabel("amplitude")
plt.grid()
plt.show()




ramp = us.ramp_signal(n)
addedsignal = op.signaladdition(unitstepsignal,ramp)
plt.stem(n,addedsignal, basefmt= " ")
plt.title("UNIT STEP+RAMP")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid()
plt.show()





cosine = ts.cosinewave(2,5,0,t)
multiplysignal = op.signalmultiplication(sine,cosine)
plt.plot(t,multiplysignal)
plt.title("SINE - COSINE")
plt.xlabel("time")
plt.ylabel("amplitude")
plt.grid()
plt.show()
