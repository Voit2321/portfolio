"""Перевірка контрасту двох кольорів за формулою WCAG 2.2.

Запуск:  python contrast.py "#2b1d14" "#fff8ef"
"""
import sys


def hex_to_rgb(color):
    """Перетворює '#ffffff' або '#fff' на три числа від 0 до 255."""
    color = color.strip().lstrip("#")
    if len(color) == 3:
        color = "".join(ch * 2 for ch in color)
    if len(color) != 6 or any(ch not in "0123456789abcdefABCDEF" for ch in color):
        raise ValueError("Колір треба вводити у форматі #RRGGBB або #RGB")
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    """Відносна яскравість кольору: 0 - чорний, 1 - білий."""
    channels = []
    for value in rgb:
        value = value / 255
        if value <= 0.04045:
            channels.append(value / 12.92)
        else:
            channels.append(((value + 0.055) / 1.055) ** 2.4)
    red, green, blue = channels
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(text_color, background):
    """Контраст від 1 (однакові кольори) до 21 (чорний на білому)."""
    first = luminance(hex_to_rgb(text_color))
    second = luminance(hex_to_rgb(background))
    lighter, darker = max(first, second), min(first, second)
    return (lighter + 0.05) / (darker + 0.05)


def check(ratio):
    """Порівнює контраст із порогами WCAG."""
    return {
        "AA, звичайний текст (4.5)": ratio >= 4.5,
        "AA, великий текст (3.0)": ratio >= 3,
        "AAA, звичайний текст (7.0)": ratio >= 7,
    }


def main():
    if len(sys.argv) == 3:
        text_color, background = sys.argv[1], sys.argv[2]
    else:
        text_color = input("Колір тексту (#RRGGBB): ")
        background = input("Колір фону (#RRGGBB): ")

    try:
        ratio = contrast_ratio(text_color, background)
    except ValueError as error:
        print("Помилка:", error)
        sys.exit(1)

    print(f"Контраст: {ratio:.2f}:1")
    for rule, passed in check(ratio).items():
        print(("[так] " if passed else "[ні]  ") + rule)

    if ratio < 4.5:
        print("Порада: збільш різницю між кольором тексту й фону")


if __name__ == "__main__":
    main()
