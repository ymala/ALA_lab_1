import numpy as np


def stretch(X: np.ndarray, a: float, b: float) -> np.ndarray:
    X_copy = X.copy()
    A = np.eye(2)
    A[0, 0] = a
    A[1, 1] = b

    print("stretch matrix: ")
    print(A)
    print()
    return A @ X_copy


def  shear(X: np.ndarray, a: float, b: float) -> np.ndarray:
    X_copy = X.copy()
    A = np.ones((2, 2))
    A[0, 1] = a
    A[1, 0] = b

    print("shear matrix: ")
    print(A)
    print()
    return A @ X_copy


def reflection(X: np.ndarray, a: float, b: float) -> np.ndarray:
    X_copy = X.copy()
    factor = 1 / (a**2 + b**2)
    A = np.zeros((2, 2))
    A[0, 0] = a**2 - b**2
    A[1, 1] = b ** 2 - a ** 2
    A[0, 1] = 2*a*b
    A[1, 0] = 2 * a * b
    A = A * factor

    print("reflection matrix: ")
    print(A)
    print()
    return A @ X_copy

def rotation(X: np.ndarray, angle_in_degrees: float) -> np.ndarray:
    X_copy = X.copy()
    radians = angle_in_degrees * np.pi / 180
    A = np.zeros((2, 2))
    A[0, 0] = np.cos(radians)
    A[1, 1] = np.cos(radians)
    A[0, 1] = - np.sin(radians)
    A[1, 0] = np.sin(radians)

    print("rotation matrix: ")
    print(A)
    print()
    return A @ X_copy