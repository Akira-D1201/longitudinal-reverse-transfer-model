# -*- coding: utf-8 -*-
"""
Minimal Lexical Competition Model: Simulating L3 Japanese influence on L1 Chinese word recognition
Based on the BIA+ model (Dijkstra & Van Heuven, 2002)

Research Question:
How does the activation level of L1 Chinese words change during 6 months of learning
Japanese cognates by zero-beginner learners?
"""

import numpy as np
import matplotlib.pyplot as plt

# =============================================
# 1. Initial Parameter Settings
# =============================================

# --- Baseline activation levels for lexical nodes (range 0 to 1) ---
L1_baseline = 0.8  # Chinese word (e.g., "大学")
L2_baseline = 0.5  # English word (e.g., "university")
L3_baseline = 0.1  # Japanese word (e.g., "大学")

# --- Competition inhibition strength ---
inhibition = 0.5  # Increase to make L3's influence visible

# --- Learning parameter ---
learning_rate = 0.005  # Moderate learning rate

# --- Simulation time settings ---
days = 180  # Simulate 6 months

# --- Measurement time points (month -> day) ---
measurement_months = {
    0: 0,
    1: 30,
    3: 90,
    6: 180
}

print("Parameters set. L1 baseline =", L1_baseline, ", L3 baseline =", L3_baseline)


# =============================================
# 2. Core Simulation Function (corrected)
# =============================================

def simulate_word_competition(L1_base, L3_base,
                              inhibition=0.5,  # strong inhibition
                              decay=0.1,
                              input_strength=0.1,  # <-- KEY: lowered input strength
                              steps=100):  # <-- more steps for stability
    """
    Simulate competition with sustained external input.
    """
    L1_act = np.zeros(steps)
    L3_act = np.zeros(steps)

    L1_act[0] = 0.0
    L3_act[0] = 0.0

    for t in range(1, steps):
        # External input proportional to baseline
        inp_L1 = input_strength * L1_base
        inp_L3 = input_strength * L3_base

        # Decay
        decay_L1 = decay * L1_act[t - 1]
        decay_L3 = decay * L3_act[t - 1]

        # Mutual inhibition
        inhib_L1 = inhibition * L3_act[t - 1]
        inhib_L3 = inhibition * L1_act[t - 1]

        # Update
        L1_act[t] = L1_act[t - 1] + inp_L1 - decay_L1 - inhib_L1
        L3_act[t] = L3_act[t - 1] + inp_L3 - decay_L3 - inhib_L3

        L1_act[t] = max(0, L1_act[t])
        L3_act[t] = max(0, L3_act[t])

    return np.max(L1_act)


# =============================================
# 3. Longitudinal Simulation
# =============================================

results = {}
daily_L1_peaks = []
daily_L3_baselines = []

for day in range(0, days + 1):
    daily_L3_baselines.append(L3_baseline)
    L1_peak = simulate_word_competition(L1_baseline, L3_baseline, inhibition)
    daily_L1_peaks.append(L1_peak)

    for month, measurement_day in measurement_months.items():
        if day == measurement_day:
            results[month] = {
                'day': day,
                'L1_peak': L1_peak,
                'L3_baseline': L3_baseline
            }
            print(f"Month {month} (Day {day}): L1 peak = {L1_peak:.4f}, L3 baseline = {L3_baseline:.4f}")
            break

    L3_baseline += learning_rate

# =============================================
# 4. Visualization
# =============================================

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.plot(daily_L1_peaks, color='blue', linewidth=1)
ax1.set_title('L1 Peak Activation Over 6 Months')
ax1.set_xlabel('Day')
ax1.set_ylabel('L1 Peak Activation')
ax1.axhline(y=daily_L1_peaks[0], color='gray', linestyle='--', label='Baseline')
ax1.legend()

months = list(results.keys())
l1_peaks = [results[m]['L1_peak'] for m in months]
l3_bases = [results[m]['L3_baseline'] for m in months]

x = np.arange(len(months))
width = 0.35
ax2.bar(x - width / 2, l1_peaks, width, label='L1 Peak', color='blue', alpha=0.7)
ax2.bar(x + width / 2, l3_bases, width, label='L3 Baseline', color='red', alpha=0.7)
ax2.set_title('L1 Peak vs L3 Baseline')
ax2.set_ylabel('Activation')
ax2.set_xticks(x)
ax2.set_xticklabels([f'Month {m}' for m in months])
ax2.legend()

plt.tight_layout()
plt.savefig('reverse_transfer_simulation.png', dpi=150)
plt.show()

print("\n===== SIMULATION COMPLETE =====")