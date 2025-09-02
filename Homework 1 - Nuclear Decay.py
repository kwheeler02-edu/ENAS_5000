# Installing packages

import numpy as np
from matplotlib import pyplot as plt

# Creating model

m_0 = 12 # Initial mass
m_IV = 9.1 # Initial value problem mass
t_IV = 4 # Initial value problem time

c = -(1/t_IV) * np.log(m_IV/m_0) # Model constant value
t_half = np.log(2)/c # Half life

print("Half Life: " + str(round(t_half, 2)) + " min")

# Creating figure

t = np.linspace(0, 30, 100)
m = m_0 * np.exp(-1*c*t)

fig, ax = plt.subplots()

ax.plot(t, m, label = "Mass")
ax.axvline(t_half, linestyle = '--', color = 'k')
ax.axhline(m_0/2, linestyle = '--', color = 'k')

# Formatting and labeling

ax.set_title("Radioactive Decay")
ax.set_xlabel("Time [min]")
ax.set_ylabel("Mass [g]")

ax.set_xlim((0, 30))

ax.annotate("$m_{1/2}$" + f" = {m_0/2}", (0.5, m_0/2 + 0.5), fontsize = 12)
ax.annotate("$t_{1/2}$" + f" = {round(t_half,2)}", (t_half + 0.5, 2), fontsize = 12)

plt.legend()

plt.show()