import numpy as np
import matplotlib.pyplot as plt
import xpplab as xs

z_values = np.linspace(0, 0.15, 151)

def plot_ofc_bifurcation(ode_file):
    m = xs.load(ode_file)

    # AUTO bifurcation diagram
    m.parameters["z"] = 0
    d = m.auto.equilibria("z", parmax=0.15)
    d.special()
    m.auto.diagram.plot("O")

    try:
        hb = d.first("HB")
        if hb is not None:
            orbits = m.auto.continue_from(
                hb, 
                "periodic",
                parmax=0.15,
                nmax =500)
            orbits.special()
            m.auto.diagram.plot("O")
    except Exception as exc:
        print(f"Periodic continuation skipped/failed: {exc}")

    plt.xlabel("OFC self inhibition (z)")
    plt.ylabel("OFC activity (O)")

# Model 1: linear coupling
plot_ofc_bifurcation(ode_file = "comorbid_linear.ode")
plt.title("OFC bifurcation diagram (linear model)")

# Model 2: sigmoid (Wilson-Cowan) coupling
plot_ofc_bifurcation(ode_file = "comorbid_sigmoid.ode")
plt.title("OFC bifurcation diagram (sigmoid model)")

# Model 3: peicewise linear coupling
plot_ofc_bifurcation(ode_file = "comorbid_pwl.ode")
plt.title("OFC bifurcation diagram (piecewise model)")

plt.show()
