import numpy as np


def rotate_xy(X: np.ndarray, angle_in_degrees: float) -> np.ndarray:
    X_copy = X.copy()
    radians = angle_in_degrees * np.pi / 180
    A = np.eye(3)
    A[0, 0] = np.cos(radians)
    A[1, 1] = np.cos(radians)
    A[0, 1] = - np.sin(radians)
    A[1, 0] = np.sin(radians)

    print("rotation matrix (xy): ")
    print(A)
    print()
    return A @ X_copy


def rotate_yz(X: np.ndarray, angle_in_degrees: float) -> np.ndarray:
    X_copy = X.copy()
    radians = angle_in_degrees * np.pi / 180
    A = np.eye(3)
    A[2, 2] = np.cos(radians)
    A[1, 1] = np.cos(radians)
    A[1, 2] = - np.sin(radians)
    A[2, 1] = np.sin(radians)

    print("rotation matrix (yz): ")
    print(A)
    print()
    return A @ X_copy


def rotate_xz(X: np.ndarray, angle_in_degrees: float) -> np.ndarray:
    X_copy = X.copy()
    radians = angle_in_degrees * np.pi / 180
    A = np.eye(3)
    A[0, 0] = np.cos(radians)
    A[2, 2] = np.cos(radians)
    A[0, 2] = - np.sin(radians)
    A[2, 0] = np.sin(radians)

    print("rotation matrix (xz): ")
    print(A)
    print()
    return A @ X_copy