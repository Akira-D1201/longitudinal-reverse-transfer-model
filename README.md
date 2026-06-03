# Longitudinal Reverse Transfer Model

A computational model simulating the longitudinal dynamics of L3-to-L1 reverse transfer during 6 months of Japanese cognate learning. Based on the BIA+ framework (Dijkstra & Van Heuven, 2002).

## Research Question

How does L1 Chinese word activation change **over time** during 6 months of L3 Japanese cognate learning? Does the reverse transfer effect emerge gradually or at a critical tipping point?

## Theoretical Framework

This model is based on the BIA+ model of bilingual word recognition. It simulates lexical competition between L1 (Chinese) and L3 (Japanese) word nodes during cognate processing (e.g., 大学 in both Chinese and Japanese). The key extension is the **longitudinal learning mechanism**: L3 baseline activation increases daily, simulating vocabulary acquisition over 6 months.

## Model Logic

1. Three lexical nodes: L1 (Chinese), L2 (English), L3 (Japanese).
2. **Longitudinal learning**: L3 baseline activation increases by a fixed learning rate each simulated day.
3. At four measurement points (Month 0, 1, 3, 6), the model simulates a word recognition event with sustained external input.
4. L1 and L3 nodes compete via mutual inhibition.
5. L1 peak activation is recorded at each time point to track the **time course** of reverse transfer.

## Key Findings

- **Month 0–3 (Plateau Phase)**: L1 peak activation remains stable at 0.80. L3 has not yet accumulated sufficient strength to disrupt L1 processing.
- **Month 3–6 (Inhibition Breakout)**: L1 peak activation drops sharply from 0.80 to ~0.10. This nonlinear decline suggests that reverse transfer follows a **tipping-point dynamic** rather than a gradual linear trend.
- The critical transition period is predicted to occur between Month 3 and Month 6.

## Implications for Longitudinal Experimental Design

The model predicts that L3-to-L1 inhibition does **not** emerge gradually, but rather appears suddenly after an accumulation period. A longitudinal neuroimaging study should therefore:

1. Place **dense measurement points** between Month 3 and Month 6 to capture the predicted behavioral shift.
2. Track **neural compensatory mechanisms** (e.g., prefrontal-temporal functional connectivity) during the plateau phase, before behavioral deficits emerge.
3. Use EEG (N2, N400) and fMRI to identify neural markers that **predict** the upcoming behavioral tipping point.

## File Structure

- `reverse_transfer_longitudinal_model.py`: Python implementation of the longitudinal model.
- `reverse_transfer_simulation.png`: Visualization of L1 peak activation trajectory over 6 months.

## Requirements

- Python 3.8+
- NumPy
- Matplotlib

## Author

Wenjing DUAN

## License
This project is shared for academic portfolio and research transparency purposes.
If you use or adapt this code, please cite this repository.

This project is for academic portfolio purposes.
