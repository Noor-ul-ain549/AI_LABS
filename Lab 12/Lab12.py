
import os
import logging
import warnings
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

from autils import load_data, sigmoid

# --------------------------------------------------
# Configuration
# --------------------------------------------------

logging.getLogger("tensorflow").setLevel(logging.ERROR)

tf.autograph.set_verbosity(0)

warnings.simplefilter(
    action="ignore",
    category=FutureWarning
)

np.random.seed(42)
tf.random.set_seed(42)


# --------------------------------------------------
# Step 1: Load Dataset
# --------------------------------------------------

X, y = load_data()

X = np.asarray(X, dtype=np.float32)
y = np.asarray(y, dtype=np.float32)

if X.ndim != 2 or X.shape[1] != 400:
    raise ValueError(
        f"Expected X shape (m, 400), got {X.shape}"
    )

if y.ndim == 1:
    y = y.reshape(-1, 1)

if y.shape != (X.shape[0], 1):
    raise ValueError(
        f"Expected y shape ({X.shape[0]}, 1), got {y.shape}"
    )

m, n = X.shape

if m == 0:
    raise ValueError("Dataset is empty.")

if not np.all(np.isfinite(X)):
    raise ValueError("X contains NaN or infinite values.")

if not np.all(np.isfinite(y)):
    raise ValueError("y contains NaN or infinite values.")

if not np.all((y == 0) | (y == 1)):
    raise ValueError("Labels must contain only 0 and 1.")


# --------------------------------------------------
# Step 2: Display Dataset
# --------------------------------------------------

print("\nFirst element of X:")
print(X[0])

print("\nFirst element of y:", y[0, 0])
print("Last element of y:", y[-1, 0])


# --------------------------------------------------
# Step 3: Dataset Shape
# --------------------------------------------------

print("\nDataset Information")

print("Shape of X:", X.shape)
print("Shape of y:", y.shape)


# --------------------------------------------------
# Step 4: Visualize Dataset
# --------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))

fig.tight_layout(pad=0.1)

for ax in axes.flat:

    random_index = np.random.randint(m)

    image = X[random_index].reshape(20, 20).T

    ax.imshow(image, cmap="gray")

    ax.set_title(int(y[random_index, 0]))

    ax.set_axis_off()

plt.show()


# --------------------------------------------------
# Step 5: Create Neural Network
# --------------------------------------------------

model = Sequential(
    [
        tf.keras.Input(shape=(400,)),

        Dense(
            25,
            activation="sigmoid",
            name="layer1"
        ),

        Dense(
            15,
            activation="sigmoid",
            name="layer2"
        ),

        Dense(
            1,
            activation="sigmoid",
            name="layer3"
        )
    ],
    name="my_model"
)


# --------------------------------------------------
# Step 6: Model Summary
# --------------------------------------------------

model.summary()


# --------------------------------------------------
# Step 7: Check Parameters
# --------------------------------------------------

L1_num_params = 400 * 25 + 25

L2_num_params = 25 * 15 + 15

L3_num_params = 15 * 1 + 1

print("\nNumber of Parameters")

print("L1 params =", L1_num_params)

print("L2 params =", L2_num_params)

print("L3 params =", L3_num_params)


# --------------------------------------------------
# Step 8: Get Model Layers and Weights
# --------------------------------------------------

layer1, layer2, layer3 = model.layers

W1, b1 = layer1.get_weights()

W2, b2 = layer2.get_weights()

W3, b3 = layer3.get_weights()

print("\nWeight Shapes")

print("W1:", W1.shape, "b1:", b1.shape)

print("W2:", W2.shape, "b2:", b2.shape)

print("W3:", W3.shape, "b3:", b3.shape)


# --------------------------------------------------
# Step 9: Compile and Train Model
# --------------------------------------------------

model.compile(
    loss=tf.keras.losses.BinaryCrossentropy(),

    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.001
    ),

    metrics=["accuracy"]
)

history = model.fit(
    X,
    y,
    epochs=20,
    batch_size=32,
    verbose=1
)

# Step 9.1: Evaluate Model

loss, accuracy = model.evaluate(X, y, verbose=0)

print("\nModel Evaluation:")
print("Loss:", loss)
print("Accuracy:", accuracy * 100, "%")
# --------------------------------------------------
# Step 10: Predictions
# --------------------------------------------------

index_zero = 0

index_one = min(500, m - 1)

prediction_zero = model.predict(
    X[index_zero:index_zero + 1],
    verbose=0
)

print("\nPredicting first example:")

print(prediction_zero)

prediction_one = model.predict(
    X[index_one:index_one + 1],
    verbose=0
)

print("\nPredicting another example:")

print(prediction_one)

yhat = int(prediction_one[0, 0] >= 0.5)

print("Prediction after threshold:", yhat)


# --------------------------------------------------
# Step 11: TensorFlow Predictions
# --------------------------------------------------

tf_predictions = model.predict(
    X,
    verbose=0
)

tf_yhat = (tf_predictions >= 0.5).astype(int)

fig, axes = plt.subplots(8, 8, figsize=(8, 8))

fig.tight_layout(
    pad=0.1,
    rect=[0, 0.03, 1, 0.92]
)

for ax in axes.flat:

    random_index = np.random.randint(m)

    image = X[random_index].reshape(20, 20).T

    ax.imshow(image, cmap="gray")

    ax.set_title(
        f"{int(y[random_index, 0])}, "
        f"{int(tf_yhat[random_index, 0])}"
    )

    ax.set_axis_off()

fig.suptitle("Label, yhat", fontsize=16)

plt.show()


# --------------------------------------------------
# Step 12: NumPy Dense Function
# --------------------------------------------------

def my_dense(a_in, W, b, g):

    a_in = np.asarray(a_in)

    W = np.asarray(W)

    b = np.asarray(b)

    if a_in.ndim != 1:
        raise ValueError(
            "my_dense expects a single 1D input."
        )

    if W.ndim != 2:
        raise ValueError(
            "W must be a 2D matrix."
        )

    if W.shape[0] != a_in.shape[0]:
        raise ValueError(
            "Input and weight dimensions do not match."
        )

    if b.shape != (W.shape[1],):
        raise ValueError(
            "Invalid bias shape."
        )

    z = np.dot(a_in, W) + b

    return g(z)


# --------------------------------------------------
# Step 13: Test my_dense
# --------------------------------------------------

x_tst = 0.1 * np.arange(1, 3, 1).reshape(2,)

W_tst = 0.1 * np.arange(1, 7, 1).reshape(2, 3)

b_tst = 0.1 * np.arange(1, 4, 1).reshape(3,)

A_tst = my_dense(
    x_tst,
    W_tst,
    b_tst,
    sigmoid
)

print("\nmy_dense test:")

print(A_tst)


# --------------------------------------------------
# Step 14: NumPy Sequential Model
# --------------------------------------------------

def my_sequential(x, W1, b1, W2, b2, W3, b3):

    a1 = my_dense(x, W1, b1, sigmoid)

    a2 = my_dense(a1, W2, b2, sigmoid)

    a3 = my_dense(a2, W3, b3, sigmoid)

    return a3


# --------------------------------------------------
# Step 15: Copy Trained Weights
# --------------------------------------------------

W1_tmp, b1_tmp = layer1.get_weights()

W2_tmp, b2_tmp = layer2.get_weights()

W3_tmp, b3_tmp = layer3.get_weights()


# --------------------------------------------------
# Step 16: NumPy Predictions
# --------------------------------------------------

prediction = my_sequential(
    X[0],
    W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

yhat = int(np.asarray(prediction).item() >= 0.5)

print("\nNumPy Prediction:")

print("yhat =", yhat, "label =", y[0, 0])


prediction = my_sequential(
    X[index_one],
    W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

yhat = int(np.asarray(prediction).item() >= 0.5)

print("yhat =", yhat, "label =", y[index_one, 0])


# --------------------------------------------------
# Step 17: Compare TensorFlow and NumPy
# --------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))

fig.tight_layout(
    pad=0.1,
    rect=[0, 0.03, 1, 0.92]
)

for ax in axes.flat:

    random_index = np.random.randint(m)

    image = X[random_index].reshape(20, 20).T

    my_prediction = my_sequential(
        X[random_index],
        W1_tmp, b1_tmp,
        W2_tmp, b2_tmp,
        W3_tmp, b3_tmp
    )

    my_yhat = int(
        np.asarray(my_prediction).item() >= 0.5
    )

    tf_yhat_value = int(
        tf_yhat[random_index, 0]
    )

    ax.imshow(image, cmap="gray")

    ax.set_title(
        f"{int(y[random_index, 0])}, "
        f"{tf_yhat_value}, {my_yhat}"
    )

    ax.set_axis_off()

fig.suptitle(
    "Label, yhat TensorFlow, yhat NumPy",
    fontsize=16
)

plt.show()


# --------------------------------------------------
# Step 18: Vectorized Dense Function
# --------------------------------------------------

def my_dense_v(A_in, W, b, g):

    A_in = np.asarray(A_in)

    W = np.asarray(W)

    b = np.asarray(b)

    if A_in.ndim not in (1, 2):
        raise ValueError(
            "Input must be either 1D or 2D."
        )

    if W.ndim != 2:
        raise ValueError(
            "W must be a 2D matrix."
        )

    if A_in.shape[-1] != W.shape[0]:
        raise ValueError(
            "Input and weight dimensions do not match."
        )

    if b.shape not in (
        (W.shape[1],),
        (1, W.shape[1])
    ):
        raise ValueError(
            "Invalid bias shape."
        )

    Z = np.matmul(A_in, W) + b

    return g(Z)


# --------------------------------------------------
# Step 19: Test my_dense_v
# --------------------------------------------------

X_tst = 0.1 * np.arange(1, 9, 1).reshape(4, 2)

W_tst = 0.1 * np.arange(1, 7, 1).reshape(2, 3)

b_tst = 0.1 * np.arange(1, 4, 1).reshape(1, 3)

A_tst = my_dense_v(
    X_tst,
    W_tst,
    b_tst,
    sigmoid
)

print("\nVectorized Dense Test:")

print(A_tst)


# --------------------------------------------------
# Step 20: Vectorized Sequential Model
# --------------------------------------------------

def my_sequential_v(X, W1, b1, W2, b2, W3, b3):

    A1 = my_dense_v(X, W1, b1, sigmoid)

    A2 = my_dense_v(A1, W2, b2, sigmoid)

    A3 = my_dense_v(A2, W3, b3, sigmoid)

    return A3


# --------------------------------------------------
# Step 21: Predict All Examples
# --------------------------------------------------

Prediction = my_sequential_v(
    X,
    W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

print("\nPrediction shape:", Prediction.shape)


# --------------------------------------------------
# Step 22: Apply Threshold
# --------------------------------------------------

Yhat = (Prediction >= 0.5).astype(int)

print("Predict a zero:", Yhat[0])

print("Predict another example:", Yhat[index_one])


# --------------------------------------------------
# Step 23: Visualize Final Predictions
# --------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))

fig.tight_layout(
    pad=0.1,
    rect=[0, 0.03, 1, 0.92]
)

for ax in axes.flat:

    random_index = np.random.randint(m)

    image = X[random_index].reshape(20, 20).T

    ax.imshow(image, cmap="gray")

    ax.set_title(
        f"{int(y[random_index, 0])}, "
        f"{int(Yhat[random_index, 0])}"
    )

    ax.set_axis_off()

fig.suptitle("Label, Yhat", fontsize=16)

plt.show()


# --------------------------------------------------
# Step 24: Show Misclassified Image
# --------------------------------------------------

errors = np.where(
    y != Yhat
)

if len(errors[0]) > 0:

    random_index = errors[0][0]

    image = X[random_index].reshape(20, 20).T

    plt.figure(figsize=(2, 2))

    plt.imshow(image, cmap="gray")

    plt.title(
        f"{int(y[random_index, 0])}, "
        f"{int(Yhat[random_index, 0])}"
    )

    plt.axis("off")

    plt.show()

else:

    print("\nNo misclassified examples found.")


# --------------------------------------------------
# Step 25: Unit Tests
# --------------------------------------------------

# IMPORTANT:
# Your test file must be named public_tests.py

from public_tests import test_c1, test_c2, test_c3

print("\nRunning Unit Tests...")

test_c1(model)

test_c2(my_dense)

test_c3(my_dense_v)

print("\nAll Lab12 steps completed successfully!")
