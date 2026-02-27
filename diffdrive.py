
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


r  = 0.1
L  = 0.9
dt = 0.1
t  = np.arange(0, 10 + dt, dt)
N  = len(t)

omega_l = np.full(N, 5.0)
omega_r = np.full(N, 5.0)

for k, tk in enumerate(t):
    # Left wheel overrides
    if 2.0 <= tk <= 3.0:    omega_l[k] = 20.0
    elif 6.0 <= tk <= 7.5:  omega_l[k] = 20.0

    # Right wheel overrides
    if 4.0 <= tk <= 5.0:    omega_r[k] = 20.0
    elif 8.5 <= tk <= 9.0:  omega_r[k] = 20.0


v     = (r / 2.0) * (omega_r + omega_l)   # linear velocity
omega = (r / L)   * (omega_r - omega_l)   # angular velocity


x     = np.zeros(N)
y     = np.zeros(N)
theta = np.zeros(N)

x[0]     = 1.0
y[0]     = 1.0
theta[0] = 1.0

for k in range(N - 1):

    x_dot     = v[k] * np.cos(theta[k])
    y_dot     = v[k] * np.sin(theta[k])
    theta_dot = omega[k]

    x[k+1]     = x[k]     + x_dot     * dt
    y[k+1]     = y[k]     + y_dot     * dt
    theta[k+1] = theta[k] + theta_dot * dt


fig = plt.figure(figsize=(14, 10), facecolor='#0a1628')
fig.suptitle('Differential Drive Robot — Euler Simulation  (Q3)',
             fontsize=16, color='white', fontweight='bold', y=0.98)

gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.45, wspace=0.35)

ACCENT   = '#38bdf8'
LINE_CLR = '#fb923c'
GRID_CLR = '#1e3050'
AX_BG    = '#0d1f38'

def style_ax(ax, title, xlabel, ylabel):
    ax.set_facecolor(AX_BG)
    ax.set_title(title, color='white', fontsize=11, pad=8)
    ax.set_xlabel(xlabel, color='#94a3b8', fontsize=9)
    ax.set_ylabel(ylabel, color='#94a3b8', fontsize=9)
    ax.tick_params(colors='#94a3b8', labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID_CLR)
    ax.grid(True, color=GRID_CLR, linewidth=0.6, linestyle='--')

ax1 = fig.add_subplot(gs[0, 0])
ax1.plot(x, y, color=ACCENT, linewidth=1.8, label='Trajectory')
ax1.plot(x[0], y[0], 'o', color='lime',   markersize=7, label='Start')
ax1.plot(x[-1], y[-1], 's', color='gold', markersize=7, label='End')
style_ax(ax1, 'Trajectory  (x vs y)', 'x  [m]', 'y  [m]')
ax1.legend(fontsize=8, facecolor='#0d1f38', labelcolor='white', framealpha=0.7)


ax2 = fig.add_subplot(gs[0, 1])
ax2.plot(t, x, color=ACCENT, linewidth=1.8)
style_ax(ax2, 'x  vs  Time', 'time  [s]', 'x  [m]')

ax3 = fig.add_subplot(gs[1, 0])
ax3.plot(t, y, color=LINE_CLR, linewidth=1.8)
style_ax(ax3, 'y  vs  Time', 'time  [s]', 'y  [m]')

ax4 = fig.add_subplot(gs[1, 1])
ax4.plot(t, theta, color='#c084fc', linewidth=1.8)
style_ax(ax4, 'θ  vs  Time', 'time  [s]', 'θ  [rad]')

plt.savefig('C:/Users/ASUS/Downloads/RoboticsHW/q3_diffdrive_plots.png',
            dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
plt.show()
print("Q3 simulation complete — plots saved.")
