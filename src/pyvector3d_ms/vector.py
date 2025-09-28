from __future__ import annotations


class Vector3D:
    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other: Vector3D) -> Vector3D:
        if not isinstance(other, Vector3D):
            raise TypeError("Operand must be an instance of Vector3D")
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: Vector3D) -> Vector3D:
        if not isinstance(other, Vector3D):
            raise TypeError("Operand must be an instance of Vector3D")
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar: float) -> Vector3D:
        if not isinstance(scalar, (int, float)):
            raise TypeError("Operand must be a numeric type")
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)

    def __truediv__(self, scalar: float) -> Vector3D:
        if not isinstance(scalar, (int, float)):
            raise TypeError("Operand must be a numeric type")
        if scalar == 0:
            raise ZeroDivisionError
        return Vector3D(self.x / scalar, self.y / scalar, self.z / scalar)


def dot(vector1: Vector3D, vector2: Vector3D) -> float:
    """Calculate the dot product of two 3D vectors.

    Parameters
    ----------
    vector1 : Vector3D
        The first vector.
    vector2 : Vector3D
        The second vector.
    Returns
    -------
    float
        The dot product of the two vectors.
    """
    if not isinstance(vector1, Vector3D) or not isinstance(  # ignore[redundant-expr]
        vector2, Vector3D
    ):
        raise TypeError("Both operands must be instances of Vector3D")
    return vector1.x * vector2.x + vector1.y * vector2.y + vector1.z * vector2.z


def cross(vector1: Vector3D, vector2: Vector3D) -> Vector3D:
    """Calculate the cross product of two 3D vectors.

    Parameters
    ----------
    vector1 : Vector3D
        The first vector.
    vector2 : Vector3D
        The second vector.
    Returns
    -------
    Vector3D
        The cross product of the two vectors.
    """
    if not isinstance(vector1, Vector3D) or not isinstance(  # ignore[redundant-expr]
        vector2, Vector3D
    ):
        raise TypeError("Both operands must be instances of Vector3D")
    return Vector3D(
        vector1.y * vector2.z - vector1.z * vector2.y,
        vector1.z * vector2.x - vector1.x * vector2.z,
        vector1.x * vector2.y - vector1.y * vector2.x,
    )
