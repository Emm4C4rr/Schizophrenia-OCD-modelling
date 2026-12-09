import numpy as np
import matplotlib.pyplot as plt
import xpplab as xs

z_values = np.linspace(0, 0.15, 151)

def plot_ofc_bifurcation(ode_file):
    m = xs.load(ode_file)
    
    # 1. simulation sweep + equilibrium
    o_max, o_min, o_eq = [], [], []
    for z in z_values:
        m.parameters["z"] = float(z)
        sol = m.run()
        tail = sol["O"][int(0.6*len(sol.t)):]
        o_max.append(tail.max())
        o_min.append(tail.min())
        try:
            eq = m.equilibrium()
            o_eq.append(eq["O"] if isinstance(eq, dict) else np.nan)
        except Exception:
            o_eq.append(np.nan)

    plt.plot(z_values, o_max)
    plt.plot(z_values, o_min)
    plt.plot(z_values, o_eq, "--")
    plt.xlabel("OFC self inhibition (z)")
    plt.ylabel("OFC activity (O)")

    # AUTO bifurcation diagram
    m.parameters["z"] = 0
    d = m.auto.equilibria("z", parmax=0.15)
    d.special()
    try:
        m.auto.diagram.plot("O")
    except Exception:
        pass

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
plt.figure() 
plot_ofc_bifurcation(ode_file = "comorbid_linear.ode")
plt.title("OFC bifurcation diagram (linear model)")

# Model 2: sigmoid (Wilson-Cowan) coupling
plt.figure()
plot_ofc_bifurcation(ode_file = "comorbid_sigmoid.ode")
plt.title("OFC bifurcation diagram (sigmoid model)")

plt.show()