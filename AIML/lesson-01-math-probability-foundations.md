# AIML Lesson 1: Linear Algebra, Calculus & Probability for ML

**Status:** Active | **Focus:** Vector Spaces, Eigendecomposition/SVD, Matrix Calculus, Bayes & MLE

---

## 1. Linear Algebra Essentials

- **Dot Product & Cosine Similarity:** $u \cdot v = \|u\| \|v\| \cos\theta$. Used in attention scores ($QK^T$) and embedding retrieval (normalized cosine similarity == dot product).
- **Rank & Invertibility:** Rank = number of linearly independent columns/rows. If $X^TX$ is singular (multicollinear features, $d > n$), $(X^TX)^{-1}$ does not exist $\implies$ motivates **Ridge ($L_2$) regularization** $(X^TX + \lambda I)^{-1}$.
- **Eigenvalues & Eigenvectors:** $Av = \lambda v$. Symmetric positive semi-definite covariance matrices ($X^TX$) have orthogonal eigenvectors and real non-negative eigenvalues (core of **PCA**).
- **Singular Value Decomposition (SVD):** Any matrix $A \in \mathbb{R}^{m \times n}$ factors as $A = U \Sigma V^T$. Used for low-rank approximation, pseudoinverse, and collaborative filtering.

---

## 2. Vector & Matrix Calculus for Optimization

- **Gradient ($\nabla_\theta L$):** Points in the direction of steepest *ascent*; gradient descent updates $\theta \leftarrow \theta - \eta \nabla_\theta L$.
- **Essential Matrix Derivatives:**
  - $\nabla_x (a^T x) = a$
  - $\nabla_x (x^T A x) = (A + A^T)x$ (or $2Ax$ when $A$ is symmetric)
  - Least squares loss $L(w) = \|Xw - y\|_2^2 \implies \nabla_w L = 2X^T(Xw - y) = 0 \implies w^* = (X^TX)^{-1}X^Ty$.
- **Chain Rule & Jacobian:** Backpropagation applies the chain rule via vector-Jacobian products (VJPs), keeping memory $O(\text{activations})$ rather than materializing full $O(d^2)$ Jacobians.

---

## 3. Probability, Distributions & Estimation

### Bayes' Theorem & Likelihood
$$P(H \mid E) = \frac{P(E \mid H) P(H)}{P(E)}$$

- **MLE (Maximum Likelihood Estimation):** $\hat{\theta}_{\text{MLE}} = \arg\max_\theta \sum_i \log P(x_i \mid \theta)$.
  - Gaussian noise assumption $\implies$ minimizing **MSE**.
  - Bernoulli likelihood $\implies$ minimizing **Binary Cross-Entropy**.
- **MAP (Maximum A Posteriori):** $\hat{\theta}_{\text{MAP}} = \arg\max_\theta [\log P(D \mid \theta) + \log P(\theta)]$.
  - Zero-mean Gaussian prior on weights $\implies$ **$L_2$ regularization**.
  - Zero-mean Laplace prior on weights $\implies$ **$L_1$ regularization** (sparsity).

### Core Distributions
- **Bernoulli / Categorical:** Binary / multi-class classification outputs.
- **Gaussian $\mathcal{N}(\mu, \sigma^2)$:** Weight initialization, noise models, Central Limit Theorem.
- **Expectation & Variance:** $\text{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$; for independent $X, Y$, $\text{Var}(aX + bY) = a^2\text{Var}(X) + b^2\text{Var}(Y)$.
  *(Critical in Transformer Scaled Dot-Product Attention: dividing $q \cdot k$ by $\sqrt{d_k}$ keeps variance at $1$ instead of $d_k$, preventing softmax saturation!)*

---

## 4. Quick Implementation Exercise (Python / NumPy)

Implement from scratch (using NumPy only, no `sklearn`):
1. Compute the closed-form Ridge Regression solution $w = (X^T X + \lambda I)^{-1} X^T y$.
2. Compute pairwise cosine similarity between a query vector $q \in \mathbb{R}^d$ and a matrix of document embeddings $E \in \mathbb{R}^{N \times d}$ in vectorized form.

```python
import numpy as np

def ridge_closed_form(X: np.ndarray, y: np.ndarray, lam: float) -> np.ndarray:
    d = X.shape[1]
    return np.linalg.solve(X.T @ X + lam * np.eye(d), X.T @ y)
```

---

## 5. Mastery Check (Required to Unlock Lesson 2)

1. Why does Scaled Dot-Product Attention divide $QK^T$ by $\sqrt{d_k}$ (in terms of variance), and what Bayesian prior corresponds to adding an **$L_2$ penalty** vs. an **$L_1$ penalty** to a loss function?

---

## 6. Notes & Solutions
*(Add your derivations, NumPy snippet, and Mastery Check answer here when ready.)*
