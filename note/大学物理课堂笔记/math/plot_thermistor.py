# -*- coding: utf-8 -*-
"""
热敏电阻实验数据处理（数据来源：手写实验记录纸 02579.jpg，2026-09-15）
表格：τ (°C) / Ig (mA) / Rt (Ω)
注：65°C 处 Rt 格子被划改，下方补写 3420（经热敏电阻 B 常数模型核验后采用）
生成：
  fig1_tau_Ig_fit.png  —— x: 温度 τ， y: Ig，散点 + 拟合曲线（二次 & 指数）
  fig2_Ig_Rt_fit.png   —— x: Ig，     y: Rt，散点 + 指数拟合曲线
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from scipy.optimize import curve_fit

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "SimSun"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
plt.rcParams["font.size"] = 12

# ------------------------- 原始数据 -------------------------
tau = np.array([40, 45, 50, 55, 60, 65, 70, 75, 80, 85], dtype=float)   # °C
Ig  = np.array([0.033, 0.077, 0.130, 0.195, 0.268, 0.344,
                0.446, 0.541, 0.638, 0.760])                            # mA
Rt  = np.array([7296, 6236, 5350, 5490, 3828, 3420,
                2840, 2990, 2190, 1899], dtype=float)                   # Ω
N = len(tau)


def r2(y, yhat):
    """决定系数 R²"""
    ss_res = np.sum((y - yhat) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return 1.0 - ss_res / ss_tot


# =====================================================================
# 图一：x = 温度 τ， y = Ig
# =====================================================================
# (1) 二次多项式拟合
c2 = np.polyfit(tau, Ig, 2)
x1 = np.linspace(tau.min(), tau.max(), 400)
y_quad = np.polyval(c2, x1)
R2_quad = r2(Ig, np.polyval(c2, tau))

# (2) 指数拟合 Ig = a·exp(b·τ) + c
def exp_model(x, a, b, c):
    return a * np.exp(b * x) + c

ae, be, ce = curve_fit(exp_model, tau, Ig, p0=[1e-4, 0.1, 0.0], maxfev=20000)[0]
y_exp = exp_model(x1, ae, be, ce)
R2_exp = r2(Ig, exp_model(tau, ae, be, ce))

fig1, ax1 = plt.subplots(figsize=(7.2, 4.8), dpi=200)
ax1.scatter(tau, Ig, s=65, c="#d64545", zorder=5,
            edgecolors="white", linewidths=0.8, label="实验数据点")
ax1.plot(x1, y_quad, "-",  color="#2b6cb0", lw=2,
         label=f"二次拟合  $R^2$ = {R2_quad:.5f}")
ax1.plot(x1, y_exp,  "--", color="#2f9e44", lw=2,
         label=f"指数拟合  $R^2$ = {R2_exp:.5f}")

ax1.text(0.035, 0.955,
         "二次拟合：$I_g$ = %.3e$\\tau^2$ + %.3e$\\tau$ + %.3e\n"
         "指数拟合：$I_g$ = %.3e$e^{%.4f\\tau}$ + %.3e"
         % (c2[0], c2[1], c2[2], ae, be, ce),
         transform=ax1.transAxes, fontsize=10.5, va="top",
         bbox=dict(boxstyle="round,pad=0.45", fc="#fffbe6", ec="#d6c68c", lw=0.8))

ax1.set_xlabel("温度  τ  (℃)")
ax1.set_ylabel("电流  $I_g$  (mA)")
ax1.set_title("温度 τ 与电流 $I_g$ 关系图（含拟合曲线）")
ax1.xaxis.set_major_locator(MultipleLocator(5))
ax1.yaxis.set_major_locator(MultipleLocator(0.1))
ax1.set_xlim(38, 87)
ax1.grid(alpha=0.30, ls=":")
ax1.legend(loc="lower right", fontsize=10.5, framealpha=0.92)
fig1.tight_layout()
fig1.savefig("fig1_tau_Ig_fit.png")
plt.close(fig1)

# =====================================================================
# 图二：x = Ig， y = Rt   （Rt = a·exp(-b·Ig)）
# =====================================================================
a2, b2 = curve_fit(lambda x, a, b: a * np.exp(-b * x), Ig, Rt,
                   p0=[1e4, 1.0], maxfev=20000)[0]
y_exp2 = a2 * np.exp(-b2 * Ig)
R2_exp2 = r2(Rt, y_exp2)

fig2, ax2 = plt.subplots(figsize=(7.2, 4.8), dpi=200)
ax2.scatter(Ig, Rt, s=65, c="#d64545", zorder=5,
            edgecolors="white", linewidths=0.8, label="实验数据点")
xg = np.linspace(Ig.min(), Ig.max(), 400)
ax2.plot(xg, a2 * np.exp(-b2 * xg), "-", color="#2f9e44", lw=2,
         label="指数拟合  $R_t = a\\,e^{-b I_g}$，  $R^2$ = %.5f" % R2_exp2)

ax2.text(0.03, 0.06,
         "拟合结果：$R_t$ = %.1f $e^{-%.3f\\,I_g}$\n$R^2$ = %.5f"
         % (a2, b2, R2_exp2),
         transform=ax2.transAxes, fontsize=10.5, va="bottom", ha="left",
         bbox=dict(boxstyle="round,pad=0.45", fc="#fffbe6", ec="#d6c68c", lw=0.8))

ax2.set_xlabel("电流  $I_g$  (mA)")
ax2.set_ylabel("电阻  $R_t$  (Ω)")
ax2.set_title("电流 $I_g$ 与电阻 $R_t$ 关系图（含拟合曲线）")
ax2.xaxis.set_major_locator(MultipleLocator(0.1))
ax2.yaxis.set_major_locator(MultipleLocator(1000))
ax2.set_xlim(-0.02, 0.80)
ax2.grid(alpha=0.30, ls=":")
ax2.legend(loc="upper right", fontsize=10.5, framealpha=0.92)
fig2.tight_layout()
fig2.savefig("fig2_Ig_Rt_fit.png")
plt.close(fig2)

# ------------------------- 数值输出 -------------------------
print("Quadratic fit : Ig = %.6e*t^2 + %.6e*t + %.6e   R2 = %.6f" % (*c2, R2_quad))
print("Exp fit       : Ig = %.6e*exp(%.6f*t) + %.6e     R2 = %.6f" % (ae, be, ce, R2_exp))
print("Rt exp fit    : Rt = %.2f*exp(-%.5f*Ig)         R2 = %.6f" % (a2, b2, R2_exp2))
print("Saved: fig1_tau_Ig_fit.png, fig2_Ig_Rt_fit.png")
