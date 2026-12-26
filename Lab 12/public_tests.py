
# UNIT TESTS

from tensorflow.keras.activations import sigmoid
from tensorflow.keras.layers import Dense
import numpy as np


# --------------------------------------------------
# TEST C1: Neural Network Model
# --------------------------------------------------

def test_c1(target):

    assert len(target.layers) == 3, \
        f"Wrong number of layers. Expected 3 but got {len(target.layers)}"

    # FIX: Compatible with newer TensorFlow/Keras
    input_shape = list(target.inputs[0].shape)

    assert input_shape == [None, 400], \
        f"Wrong input shape. Expected [None, 400] but got {input_shape}"

    expected = [
        [Dense, [None, 25], sigmoid],
        [Dense, [None, 15], sigmoid],
        [Dense, [None, 1], sigmoid]
    ]

    for i, layer in enumerate(target.layers):

        assert type(layer) == expected[i][0], \
            f"Wrong type in layer {i}"

        # FIX: Convert tuple shape into list
        output_shape = list(layer.output.shape)

        assert output_shape == expected[i][1], \
            f"Wrong output shape in layer {i}. Expected {expected[i][1]} but got {output_shape}"

        assert layer.activation == expected[i][2], \
            f"Wrong activation in layer {i}"

    print("\033[92mAll tests passed! C1")


# --------------------------------------------------
# TEST C2: NumPy Dense Function
# --------------------------------------------------

def test_c2(target):

    def linear(a):
        return a

    def linear_times3(a):
        return a * 3

    x_tst = np.array([1., 2., 3., 4.])

    W_tst = np.array([
        [1., 2.],
        [1., 2.],
        [1., 2.],
        [1., 2.]
    ])

    b_tst = np.array([0., 0.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert A_tst.shape[0] == len(b_tst)

    assert np.allclose(A_tst, [10., 20.]), \
        "Wrong output. Check the dot product"

    b_tst = np.array([3., 5.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert np.allclose(A_tst, [13., 25.]), \
        "Wrong output. Check the bias term"

    A_tst = target(x_tst, W_tst, b_tst, linear_times3)

    assert np.allclose(A_tst, [39., 75.]), \
        "Wrong activation function"

    print("\033[92mAll tests passed! C2")


# --------------------------------------------------
# TEST C3: Vectorized Dense Function
# --------------------------------------------------

def test_c3(target):

    def linear(a):
        return a

    def linear_times3(a):
        return a * 3

    # Single example
    x_tst = np.array([1., 2., 3., 4.])

    W_tst = np.array([
        [1., 2.],
        [1., 2.],
        [1., 2.],
        [1., 2.]
    ])

    b_tst = np.array([0., 0.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert A_tst.shape[0] == len(b_tst)

    assert np.allclose(A_tst, [10., 20.]), \
        "Wrong output. Check dot product"

    b_tst = np.array([3., 5.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert np.allclose(A_tst, [13., 25.]), \
        "Wrong bias term"

    A_tst = target(x_tst, W_tst, b_tst, linear_times3)

    assert np.allclose(A_tst, [39., 75.]), \
        "Wrong activation function"

    # Multiple examples
    x_tst = np.array([
        [1., 2., 3., 4.],
        [5., 6., 7., 8.]
    ])

    W_tst = np.array([
        [1., 2., 3.],
        [4., 5., 6.],
        [7., 8., 9.],
        [10., 11., 12.]
    ])

    b_tst = np.array([0., 0., 0.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert A_tst.shape == (2, 3)

    assert np.allclose(
        A_tst,
        [
            [70., 80., 90.],
            [158., 184., 210.]
        ]
    ), "Wrong dot product"

    b_tst = np.array([3., 5., 6.])

    A_tst = target(x_tst, W_tst, b_tst, linear)

    assert np.allclose(
        A_tst,
        [
            [73., 85., 96.],
            [161., 189., 216.]
        ]
    ), "Wrong bias term"

    A_tst = target(x_tst, W_tst, b_tst, linear_times3)

    assert np.allclose(
        A_tst,
        [
            [219., 255., 288.],
            [483., 567., 648.]
        ]
    ), "Wrong activation function"

    print("\033[92mAll tests passed! C3")
