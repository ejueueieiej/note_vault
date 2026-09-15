# -*- coding: utf-8 -*-
"""
非平衡电桥测量热敏电阻温度系数 —— 数据处理脚本
教材：华南农业大学 大学物理 第6章 设计性实验（P159）

数据来源：实验报告原始记录（2026-09-15）
  55℃ 的 Rt 手写读数经确认修正为 4490 Ω
  65℃ 的 Rt 被涂改覆盖，表格下方补写值为 3420 Ω

原理：
  热敏电阻  Rt = a·exp(b/T)     (6-2-2)
  电阻温度系数 α = (1/Rt)·dRt/dT = -b/T²   (6-2-3)
  线性化： ln Rt = ln a + b·(1/T)
  变换令 Y = ln Rt，X = 1/T (K⁻¹)，做最小二乘线性拟合 Y = A + B·X，
  则 a = e^A，b = B（单位 K）
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.stats import linregress

# Windows 控制台默认 GBK，强制 UTF-8 输出
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# 切换到脚本所在目录，图表统一存入同目录 figures/
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ---------- 中文字体 ----------
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "SimSun", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "stix"

# ================= 实验数据 =================
tC = np.array([40, 45, 50, 55, 60, 65, 70, 75, 80, 85], dtype=float)   # ℃
Ig = np.array([0.037, 0.077, 0.130, 0.195, 0.268, 0.344,
               0.446, 0.541, 0.638, 0.760])                            # mA
Rt = np.array([7296, 6236, 5350, 4490, 3828, 3420,
               2840, 2490, 2190, 1899], dtype=float)                   # Ω
T = tC + 273.15                                                        # 热力学温度 K

# ================= 一、t - Ig 拟合 =================
# (i) 幂律 Ig = A * t^B
def power_law(x, A, B):
    return A * np.exp(B * np.log(x))

p_pow, _ = curve_fit(power_law, tC, Ig)
Ig_pow = power_law(tC, *p_pow)
r2_pow = 1 - np.sum((Ig - Ig_pow) ** 2) / np.sum((Ig - Ig.mean()) ** 2)
print(f"[i]  幂律拟合  Ig = A*t^B     : A = {p_pow[0]:.6e}, B = {p_pow[1]:.6f}, R2 = {r2_pow:.5f}")

# (ii) 线性 Ig = A + B*t
lr_ig = linregress(tC, Ig)
Ig_lin = lr_ig.intercept + lr_ig.slope * tC
r2_lin = lr_ig.rvalue ** 2
print(f"[ii] 线性拟合  Ig = A + B*t   : A = {lr_ig.intercept:.6f}, B = {lr_ig.slope:.6f}, R2 = {r2_lin:.5f}")

# 作图用的选定拟合（幂律最优）
fit_title = f"幂律拟合 Ig = A·t^B:  A = {p_pow[0]:.4e}, B = {p_pow[1]:.4f},  R² = {r2_pow:.4f}"

# ================= 二、Rt-T 指数关系：lnRt = ln a + b·(1/T) =================
X = 1.0 / T                     # X = 1/T (K⁻¹)
Y = np.log(Rt)                  # Y = ln Rt
lr_rt = linregress(X, Y)
b_fit = lr_rt.slope             # b（单位 K）
ln_a = lr_rt.intercept          # ln a
a_fit = np.exp(ln_a)
r2_rt = lr_rt.rvalue ** 2
Rt_fit = a_fit * np.exp(b_fit / T)
print("\n================ 二、Rt = a·exp(b/T) 最小二乘拟合 ================")
print(f"Y = ln Rt 对 X = 1/T 线性拟合:  Y = {ln_a:.4f} + {b_fit:.2f}·X   (R2 = {r2_rt:.5f})")
print(f"  => a = e^({ln_a:.4f}) = {a_fit:.6e}   (量纲: 若 b/T 无量纲则 a 与 Rt 同量纲 Ω)")
print(f"  => b = {b_fit:.2f} K     (半导体热敏电阻典型值 3000~4000 K)")
print(f"  => 拟合优度 R2 = {r2_rt:.5f}")

print("\n逐点校验:  t(℃)   Rt实测   Rt拟合   相对偏差")
for i in range(len(tC)):
    print(f"          {tC[i]:>4.0f}   {Rt[i]:>6.0f}   {Rt_fit[i]:>6.0f}   {100*(Rt[i]-Rt_fit[i])/Rt[i]:+.2f}%")

# ================= 三、电阻温度系数 α =================
# 方法1：分组平均法  α = (1/Rt)·ΔRt/ΔT
print("\n================ 三、电阻温度系数 α ================")
print("方法1 分组平均法: α = (1/Rt平均)·ΔRt/ΔT，相邻两点一组")
alphas = []
for i in range(0, len(tC), 2):
    dRdt = (Rt[i + 1] - Rt[i]) / (tC[i + 1] - tC[i])
    Rmid = 0.5 * (Rt[i] + Rt[i + 1])
    Tmid = 0.5 * (T[i] + T[i + 1])
    a_i = dRdt / Rmid
    alphas.append(a_i)
    print(f"  {tC[i]:.0f}~{tC[i+1]:.0f}℃ (T平均={Tmid:.2f}K, Rt平均={Rmid:.0f}Ω):  "
          f"ΔRt/ΔT={dRdt:+.2f} Ω/K,  α = {a_i*100:+.3f}e-2 K^-1")
alpha_mean = float(np.mean(alphas))
print(f"  => 5 组平均: α平均 = {alpha_mean*100:.3f}e-2 K^-1")
print(f"  => 换算成常见写法: α = -{abs(alpha_mean):.4f} K⁻¹ (负号表示电阻随温度升高而减小)")

# 方法2：公式法 α(T) = -b/T²
print("\n方法2 公式法: α(T) = -b/T²")
alphas_formula = -b_fit / T ** 2
for i in range(len(tC)):
    print(f"  {tC[i]:>3.0f}℃  T={T[i]:.2f}K:  α = {alphas_formula[i]*100:+.4f}e-2 K^-1")
alpha_formula_mean = float(np.mean(alphas_formula))
print(f"  => 逐点平均: α平均 = {alpha_formula_mean*100:.3f}e-2 K^-1")

# ================= 四、图 1: t - Ig =================
fig, ax = plt.subplots(figsize=(8.5, 5.6), dpi=200)
ax.scatter(tC, Ig, s=55, color="#c0392b", zorder=5, label="实验数据点")
tt = np.linspace(tC.min(), tC.max(), 200)
ax.plot(tt, power_law(tt, *p_pow), lw=2, color="#1a5276", label=fit_title)
ax.set_xlabel("温度 t / ℃", fontsize=12)
ax.set_ylabel("非平衡电桥电流 $I_g$ / mA", fontsize=12)
ax.set_title("热敏电阻定标曲线  $t$–$I_g$", fontsize=14, pad=10)
ax.grid(alpha=0.3, ls="--")
ax.legend(fontsize=9.5, loc="upper left")
for xi, yi in zip(tC, Ig):
    ax.annotate(f"{yi:.3f}", (xi, yi), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=8, color="#555555")
fig.tight_layout()
fig.savefig("figures/fig1_温度-Ig定标曲线.png")
fig.savefig("figures/fig1_温度-Ig定标曲线.pdf")
plt.close(fig)

# ================= 五、图 2: Ig - Rt =================
fig, ax = plt.subplots(figsize=(8.5, 5.6), dpi=200)
ax.scatter(Ig, Rt, s=55, color="#1e8449", zorder=5, label="实验数据点")
lr_ig_rt = linregress(Ig, Rt)
xs = np.linspace(Ig.min(), Ig.max(), 200)
ax.plot(xs, lr_ig_rt.intercept + lr_ig_rt.slope * xs, lw=2, color="#7d3c98",
        label=f"线性拟合: $R_t$ = {lr_ig_rt.intercept:.0f} {lr_ig_rt.slope:+.0f}·$I_g$,  $R^2$ = {lr_ig_rt.rvalue**2:.5f}")

def power_law2(x, A, B):
    return A * x ** B

p2, _ = curve_fit(power_law2, Ig, Rt, p0=[7000, -1])
r2_p2 = 1 - np.sum((Rt - power_law2(Ig, *p2)) ** 2) / np.sum((Rt - Rt.mean()) ** 2)
ax.plot(xs, power_law2(xs, *p2), lw=1.6, ls="--", color="#b9770e",
        label=f"幂律拟合: $R_t$ = {p2[0]:.1f}·$I_g^{{{p2[1]:.3f}}}$,  $R^2$ = {r2_p2:.5f}")

ax.set_xlabel("非平衡电桥电流 $I_g$ / mA", fontsize=12)
ax.set_ylabel("热敏电阻阻值 $R_t$ / Ω", fontsize=12)
ax.set_title("热敏电阻的 $I_g$–$R_t$ 关系曲线", fontsize=14, pad=10)
ax.grid(alpha=0.3, ls="--")
ax.legend(fontsize=9, loc="upper right")
for xi, yi in zip(Ig, Rt):
    ax.annotate(f"{yi:.0f}", (xi, yi), textcoords="offset points",
                xytext=(0, 9), ha="center", fontsize=8, color="#555555")
fig.tight_layout()
fig.savefig("figures/fig2_Ig-Rt曲线.png")
fig.savefig("figures/fig2_Ig-Rt曲线.pdf")
plt.close(fig)

print("\n图片已保存:")
print("  figures/fig1_温度-Ig定标曲线.png / .pdf")
print("  figures/fig2_Ig-Rt曲线.png / .pdf")
print(f"\n=== 最终结果 ===")
print(f"a = {a_fit:.6e},  b = {b_fit:.2f} K")
print(f"α (公式法逐点平均) = {alpha_formula_mean*100:.3f}e-2 K^-1 = -{abs(alpha_formula_mean):.4f} K^-1")
print(f"α (分组平均法)     = {alpha_mean*100:.3f}e-2 K^-1")
