# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots(pixels):
    brightspot = 0
    for i in range(1, len(pixels) - 1):
        if pixels[i] > pixels[i + 1]:
            if pixels[i] > pixels[i - 1]:
                brightspot += 1

    return brightspot

pixel = [100, 120, 200, 150, 180, 160, 140]
print(f"Count = {count_bright_spots(pixel)}")