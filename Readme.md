# Bilinear Exponential Ansatz for Kepler's Equation

This repository contains the source code and numerical experiments associated with the paper:  
**"An Exponential-Trigonometric Approximant for the Numerical Solution of Kepler's Equation"**.

## 📌 Overview

The **Kepler Inversion Problem** ($M = E - e \sin E$) is a fundamental bottleneck in astrodynamics. While iterative solvers (Newton-Raphson) are precise, they depend heavily on the initial guess, especially in the near-parabolic regime ($e \to 1$).

This project implements a novel **Hybrid Closed-Form Approximant** that is:
1.  **Singularity-Free:** Handles the cubic singularity at $e=1, M=0$ naturally.
2.  **Non-Iterative:** Provides a high-precision solution using only explicit elementary functions.
3.  **Differentiable:** $C^0$ continuity is enforced across the entire domain $\mathcal{D} = [0, 2\pi] \times [0, 1)$.

## 🚀 Methodology

The global solution $\mathcal{E}(M,e)$ is defined over two regimes:

### 1. Moderate Eccentricity ($e \le 0.8$)
We use a **Physics-Informed Neural Ansatz** optimized via PyTorch. The structure is designed to respect the analytical properties of the Lagrange series:
$$ E = M + e \sin(M) \cdot \exp\left( \Phi(M,e) \right) $$
Where $\Phi(M,e)$ is a bilinear form involving harmonics $\cos(jM)$ and powers of eccentricity $e^i$.

### 2. Near-Parabolic Regime ($e > 0.8$)
We use a rigorous asymptotic expansion anchored to the parabolic baseline $E_0(M)$ (Barker's equation solution):
$$ E = E_0 - (1-e)\phi_1 - (1-e)^2\phi_2 $$

## 🛠️ Installation

### Prerequisites
The code relies on standard scientific Python libraries and PyTorch for the optimization phase.

```bash
pip install numpy matplotlib scipy torch tqdm
```

## 📂 Project Structure

*   `optimization.ipynb`: Main script to perform sensitivity analysis and train the weights $W^*$ using PyTorch.
*   `solution.py`: Main synthesis function for the proposed closed-form solution.
*   `solution_verification.ipynb`: Standalone script (NumPy only) to plot 3D surfaces and verify the solution using the pre-computed weights.

## 📊 Numerical Results

### Optimal Weights Matrix ($W^*$)
The optimization yields the following coefficients for the bilinear form:

| Harmonics ($j$) | $e^1$ (Col 1) | $e^2$ (Col 2) |
| :--- | :--- | :--- |
| $\cos(0M)$ | $0.10959$ | $-0.18067$ |
| $\cos(1M)$ | $0.84197$ | $0.12616$ |
| $\cos(2M)$ | $0.19415$ | $0.11929$ |
| $\cos(3M)$ | $-0.14967$ | $0.39253$ |
| $\cos(4M)$ | $0.00503$ | $0.06330$ |
| $\cos(5M)$ | $-0.10220$ | $0.19904$ |

### Performance Metrics
Evaluated on a dense grid $120 \times 60$:
*   **Mean Residual:** $\approx 4.6 \times 10^{-3}$ rad
*   **Max Absolute Error:** $\approx 0.12$ rad (localized strictly at the regime boundary)
*   **Execution:** Fully vectorizable, suitable for GPU batch processing.

## 📈 Visualizations

The code generates the following plots:
1.  **Sensitivity Heatmap:** Justification for the choice of $N_e=2, N_h=5$.
2.  **3D Solution Manifold:** Visual verification of smoothness.
3.  **Error Surface:** Mapping of the residual across the $(M,e)$ domain.

## 📝 Citation

If you use this code in your research, please cite:

> **Mamlankou, C., Sognombo, B., & Adetola, J.** (2026). *An Exponential-Trigonometric Approximant for the Numerical Solution of Kepler's Equation*. Université Nationale des Sciences, Technologies, Ingénierie et Mathématique (UNSTIM), École Nationale Supérieure de Génie Mathématique et Modélisation (ENSGMM), Benin.

## 👥 Authors

*   **Charbel Mamlankou** (Corresponding Author)
*   **Bernard Sognombo**
*   **Jamal Adetola**

*Université Nationale des Sciences, Technologies, Ingénierie et Mathématique (UNSTIM), École Nationale Supérieure de Génie Mathématique et Modélisation (ENSGMM), Benin*

---
*License: MIT*