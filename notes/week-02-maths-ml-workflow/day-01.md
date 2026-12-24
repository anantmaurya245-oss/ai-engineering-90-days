# AI Engineering Day 1 — ML Basics + Linear Regression + Cost Function (24 Dec 2026)

> Source: handwritten notes (photo se digital) + Andrew Ng ML Specialization C1 W1 Lab 02/03 notebooks (sir ke shared).

## 1. Machine Learning kya hai?
**Arthur Samuel (1959):** Field of study that gives computers the ability to learn without being explicitly programmed.

```
                    MACHINE LEARNING
                          |
        +-----------------+------------------+----------------+
        |                 |                  |                |
   Supervised       Unsupervised      Recommender      Reinforcement
   (x -> y,         (bina labels,      systems          learning
    right answers)   pattern dhoondho)
```

## 2. Supervised Learning
`x -> y` mapping seekhna, jahan training me right answers diye jaate hain.

Examples: spam filter · speech recognition · machine translation · online ads · self-driving car · visual inspection

```
SUPERVISED
    |
    +-- Regression      -> NUMBER predict karo
    |                      Example: house price
    |
    +-- Classification  -> CATEGORY predict karo
                           Example: breast cancer tumor (malignant / benign)
```

## 3. Unsupervised Learning
Bina labels ke data me structure/pattern dhoondhna.

```
UNSUPERVISED
    |
    +-- Clustering              -> similar cheezein group karo
    +-- Anomaly detection       -> ajeeb/outlier points pakdo
    +-- Dimensionality reduction -> features kam karo, info bachao
```

## 4. Linear Regression Model (Part 1)

### Terminology
| Symbol | Matlab |
|---|---|
| Training set | Woh data jisse model seekhta hai |
| `x` | Input / feature |
| `y` | Output / target |
| `m` | Number of training examples |
| `(x(i), y(i))` | i-th training example |
| `ŷ` (y-hat) | Model ki prediction |
| `w`, `b` | Parameters (weights/coefficients) |

### Model
```
        x  ──────►  [ f_w,b(x) = wx + b ]  ──────►  ŷ (prediction)
   (input)              model                     (output)
```

### w aur b ka asar (diagram)
```
w = 0,   b = 1.5   ->  flat line (slope nahi, sirf height 1.5)
w = 0.5, b = 0     ->  origin se uthti hui line (slope 0.5)
w = 0.5, b = 1     ->  wahi slope, lekin 1 unit upar se shuru

   y ^
     |            /   w=0.5, b=1
     |          /
     | - - - - - - -  w=0, b=1.5 (flat)
     |        /
     |      /         w=0.5, b=0
     +----------------> x
```

## 5. Cost Function
Model kitna galat hai, ye number me batata hai.

```
J(w,b) = 1/(2m) × Σ ( ŷ(i) − y(i) )²
         └──────┘   └────────────────┘
         average     har example ki galti,
                     square karke jodo
```

- **Goal:** `w` aur `b` aise choose karo ki `J(w,b)` **minimise** ho.
- Simplified model `f_w(x) = wx` (b = 0) par intuition:
  - Sahi `w` (jaise w = 1, perfect fit) → har prediction sahi → `J(w) = 0`
  - Galat `w` → predictions door → `J(w)` bada

```
   J(w) ^
        |  \           /
        |   \         /
        |    \_______/     <- sabse neeche wala point = best w
        +----------------> w
```

## 6. Aaj ke notebooks
- [Lab 02 — Model Representation](../../notebooks/C1_W1_Lab02_Model_Representation_Soln.ipynb)
- [Lab 03 — Cost Function](../../notebooks/C1_W1_Lab03_Cost_function_Soln.ipynb)

## 🧑‍🏫 Ek line me samjhao
> ML matlab data se seekhna. Linear regression me `wx + b` wali line ko cost function `J` minimise karke data par fit karte hain — J jitna chhota, model utna sahi.

## ✅ Aaj complete
- ML types + regression vs classification ✅
- Linear regression model + terminology ✅
- Cost function intuition ✅
- Lab 02 + Lab 03 notebooks studied ✅
