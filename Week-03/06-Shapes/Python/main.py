import math

from circle import Circle
from rectangle import Rectangle
from shape import Shape
from square import Square


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def main():
    shapes: list[Shape] = [
        Rectangle("red", 4, 3),
        Circle("blue", 2),
        Square("green", 5),
    ]
    for shape in shapes:
        print(f"{type(shape).__name__:<9} {shape.color:<6} "
              f"area={shape.calculate_area():.2f} "
              f"perimeter={shape.calculate_perimeter():.2f}")

    rectangle, circle, square = shapes
    check(rectangle.calculate_area() == 12, "Sipërfaqja e drejtkëndëshit")
    check(rectangle.calculate_perimeter() == 14, "Perimetri i drejtkëndëshit")
    check(math.isclose(circle.calculate_area(), 4 * math.pi), "Sipërfaqja e rrethit")
    check(math.isclose(circle.calculate_perimeter(), 4 * math.pi), "Perimetri i rrethit")
    check(square.calculate_area() == 25, "Sipërfaqja e katrorit")
    check(square.calculate_perimeter() == 20, "Perimetri i katrorit")
    check(isinstance(square, Rectangle), "Square trashëgon nga Rectangle")
    print("OK")


if __name__ == "__main__":
    main()
