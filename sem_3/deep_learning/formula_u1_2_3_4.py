'''
# DEEP LEARNING – ALL IMPORTANT FORMULAS
## Units 1, 2, 3 & 4 | PES University

# UNIT 1 – DEEP LEARNING FOUNDATIONS

## 1. Artificial Neuron

**Weighted Sum:**

z = Σ(wᵢ × xᵢ) + b

- x = Input
- w = Weight
- b = Bias
- z = Weighted sum

**Output:**

y = f(z)

## 2. Activation Functions

**ReLU:**

f(x) = max(0, x)

**Sigmoid:**

f(x) = 1 / (1 + e⁻ˣ)

**Tanh:**

f(x) = (eˣ - e⁻ˣ) / (eˣ + e⁻ˣ)

## 3. Dense Layer Parameters

Parameters = (n_in × n_out) + n_out

OR

Parameters = (n_in + 1) × n_out

Example: 5 inputs, 3 neurons

= (5 + 1) × 3 = 18

## 4. Loss Functions

**Mean Squared Error (MSE):**

MSE = (1/n) × Σ(yᵢ - ŷᵢ)²

Used for regression and image reconstruction.

**Binary Cross-Entropy (BCE):**

BCE = -[y log(p) + (1-y) log(1-p)]

Used for binary classification.

**Categorical Cross-Entropy (CCE):**

CCE = -Σ yᵢ log(ŷᵢ)

Used for multiclass classification with one-hot labels.

## 5. Gradient Descent

w_new = w_old - η × (∂L/∂w)

- w = Weight
- η = Learning rate
- L = Loss

## 6. Standardization / Normalization

z = (x - μ) / σ

- μ = Mean
- σ = Standard deviation

## 7. L2 Regularization

L_total = L_original + λΣwᵢ²

## 8. Batch Normalization

Mean:

μ_B = (1/m) × Σxᵢ

Variance:

σ²_B = (1/m) × Σ(xᵢ - μ_B)²

Normalization:

x̂ = (x - μ_B) / √(σ²_B + ε)

Output:

y = γx̂ + β

## 9. Dropout

Dropped units = Total units × Dropout rate

Kept units = Total units × (1 - Dropout rate)

Example: 100 neurons, dropout = 0.2

- Dropped = 100 × 0.2 = 20
- Kept = 100 × 0.8 = 80

---

# UNIT 2 – ADVANCED DL ARCHITECTURES AND OPTIMIZATION

## 1. CNN Output Size

Output = ⌊(N + 2P - K) / S⌋ + 1

- N = Input size
- P = Padding
- K = Kernel size
- S = Stride

Calculate height and width separately.

## 2. Convolution Parameters

Parameters = (K_h × K_w × C_in + 1) × Filters

Here, +1 represents bias.

**Without bias:**

Parameters = K_h × K_w × C_in × Filters

Example: 3×3 kernel, 3 input channels, 16 filters

= (3 × 3 × 3 + 1) × 16

= 448 parameters

## 3. Receptive Field

For stacked 3×3 convolution layers with stride 1:

RF = 1 + 2L

L = Number of convolution layers

Examples:

- 1 layer = 3×3
- 2 layers = 5×5
- 3 layers = 7×7

## 4. Pooling Output Size

Output = ⌊(N + 2P - K) / S⌋ + 1

Pooling generally has no trainable parameters.

## 5. ResNet Residual Connection

y = F(x) + x

- F(x) = Output of convolutional layers
- x = Shortcut connection

## 6. Inception Network

Output channels after concatenation:

C_out = C₁ + C₂ + C₃ + ... + Cₙ

All branches must have matching spatial dimensions.

## 7. Exponential Learning Rate Decay

LR_t = LR₀ × γ^(t/s)

- LR₀ = Initial learning rate
- γ = Decay rate
- t = Current step
- s = Decay steps

## 8. Hyperparameter Tuning

- Grid Search = Tests all selected combinations.
- Random Search = Tests randomly selected combinations.
- Bayesian Optimization = Uses previous results to select promising combinations.

---

# UNIT 3 – GENERATIVE MODELS AND INTELLIGENT SYSTEMS

## A. AUTOENCODERS

### 1. Reconstruction Loss

MSE = (1/n) × Σ(xᵢ - x̂ᵢ)²

- x = Original input
- x̂ = Reconstructed output

### 2. Compression Ratio

Compression Ratio = Input Dimension / Latent Dimension

Example:

784 / 64 = 12.25

**Percentage Reduction:**

Reduction (%) = [(Input - Latent) / Input] × 100

## B. VARIATIONAL AUTOENCODERS (VAE)

### 3. Reparameterization Trick

z = μ + σε

Where:

ε ~ N(0,1)

If the encoder predicts log variance:

σ = e^(0.5 log σ²)

Therefore:

z = μ + e^(0.5 log σ²) × ε

### 4. KL Divergence

For one latent dimension:

KL = -½(1 + log σ² - μ² - σ²)

If the network predicts log variance:

KL = -½(1 + log σ² - μ² - e^(log σ²))

### 5. VAE Total Loss

VAE Loss = Reconstruction Loss + KL Loss

**Beta-VAE:**

VAE Loss = Reconstruction Loss + β × KL Loss

## C. GENERATIVE ADVERSARIAL NETWORKS (GAN)

### 6. Binary Cross-Entropy

BCE = -[y log(p) + (1-y) log(1-p)]

**Real Image Loss:**

L_real = -log(D(x))

**Fake Image Loss:**

L_fake = -log(1 - D(G(z)))

**Discriminator Loss:**

L_D = L_real + L_fake

**Generator Loss (Non-saturating form):**

L_G = -log(D(G(z)))

### 7. DCGAN Shape Calculation

For a transposed convolution with stride 2 and padding = "same":

H_out = 2 × H_in

W_out = 2 × W_in

Example:

Input: 7×7×64

After first transposed convolution:

14×14×32

After second transposed convolution:

28×28×1

### 8. CycleGAN Cycle Consistency

**First Cycle:**

X → G(X) → F(G(X)) ≈ X

**Second Cycle:**

Y → F(Y) → G(F(Y)) ≈ Y

**Cycle Loss (MAE):**

L_cycle = (1/n) × Σ|xᵢ - x̂ᵢ|

**Total CycleGAN Objective (Simplified):**

L_total = L_adversarial + λL_cycle

## D. KNOWLEDGE DISTILLATION

### 9. Temperature Scaling

Softmax(zᵢ) = e^(zᵢ/T) / Σⱼ e^(zⱼ/T)

- T = Temperature
- Higher temperature = Softer probability distribution.
- Lower temperature = Sharper probability distribution.

### 10. Distillation Loss

L_total = αL_student + (1-α)L_distillation

- α = Balance factor
- Student loss = Hard-label loss
- Distillation loss = Difference between teacher and student soft outputs.

Some implementations multiply the distillation loss by T².

## E. MODEL COMPRESSION AND QUANTIZATION

### 11. Model Size

Model Size = Number of Parameters × Bytes per Parameter

**Data Types:**

| Data Type | Size per Parameter |
|---|---:|
| Float32 | 4 bytes |
| Float16 | 2 bytes |
| Int8 | 1 byte |

**Approximate Size After Quantization:**

New Size = Old Size × (New Bits / Old Bits)

For Float32 to Int8:

New Size = Old Size × (8/32)

Approximately 75% size reduction.

---

# UNIT 4 – EXPLAINABLE AND RESPONSIBLE AI

## 1. SHAP Explanation

Prediction = Base Value + Σ SHAP Values

SHAP values explain how much each feature contributes to a prediction.

## 2. Classification Metrics

**Accuracy:**

Accuracy = (TP + TN) / (TP + TN + FP + FN)

**Precision:**

Precision = TP / (TP + FP)

**Recall:**

Recall = TP / (TP + FN)

**F1 Score:**

F1 = 2 × (Precision × Recall) / (Precision + Recall)

**Remember:**

- TP = True Positive
- TN = True Negative
- FP = False Positive
- FN = False Negative

## 3. Federated Learning – FedAvg

W_global = [Σ(nₖ × Wₖ)] / Σnₖ

- Wₖ = Local model weights
- nₖ = Number of training samples at client k
- K = Number of clients

The server calculates a weighted average of client model weights.

## 4. Demographic Parity Difference

**Selection Rate:**

SR = Number of Selected / Total People

**Demographic Parity Difference:**

DPD = |SR_A - SR_B|

A larger difference may indicate a fairness concern.

## 5. Model Size Reduction

Reduction (%) = [(Old Size - New Size) / Old Size] × 100

## 6. Model Deployment – Latency

Average Latency = Total Inference Time / Number of Predictions

## 7. Model Performance

Throughput = Number of Predictions / Total Time

---

# MOST IMPORTANT FORMULAS TO MEMORIZE FIRST

| Unit | High-Priority Formulas |
|---|---|
| Unit 1 | MSE, BCE, CCE, Gradient Descent, Dense Parameters, Batch Normalization |
| Unit 2 | CNN Output Size, Convolution Parameters, Receptive Field, ResNet, Learning Rate Decay |
| Unit 3 | VAE Reparameterization, KL Divergence, VAE Loss, GAN Loss, Cycle Loss, Distillation Loss |
| Unit 4 | SHAP, Accuracy, Precision, Recall, F1, FedAvg, Demographic Parity |

**NUMERICAL EXAM TIP:**

For every numerical question:

1. Write the given values.
2. Write the correct formula.
3. Substitute the given values.
4. Show calculations step by step.
5. Write the final answer with its meaning.
'''