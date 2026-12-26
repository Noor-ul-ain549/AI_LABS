
import os
import numpy as np

def load_data():
    # Get the folder where autils.py is located
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Build correct dataset paths
    data_dir = os.path.join(base_dir, "data")

    X_path = os.path.join(data_dir, "X.npy")
    y_path = os.path.join(data_dir, "y.npy")

    # Check dataset files
    if not os.path.isfile(X_path):
        raise FileNotFoundError(
            f"X.npy not found. Expected location: {X_path}"
        )

    if not os.path.isfile(y_path):
        raise FileNotFoundError(
            f"y.npy not found. Expected location: {y_path}"
        )

    # Load dataset
    X = np.load(X_path)
    y = np.load(y_path)

    # Use first 1000 examples
    X = X[:1000]
    y = y[:1000]

    return X, y


def load_weights():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")

    w1 = np.load(os.path.join(data_dir, "w1.npy"))
    b1 = np.load(os.path.join(data_dir, "b1.npy"))
    w2 = np.load(os.path.join(data_dir, "w2.npy"))
    b2 = np.load(os.path.join(data_dir, "b2.npy"))

    return w1, b1, w2, b2


def sigmoid(x):
    x = np.asarray(x)
    x = np.clip(x, -500, 500)
    return 1.0 / (1.0 + np.exp(-x))
