
with open("input.txt", "r") as file:
    barcodes = file.read().splitlines()

total = 0
for barcode in barcodes:
    unique_chars = len(set(barcode.replace("?", "")))
    if unique_chars in [0, 1]:
        total += 1
        continue

    for i in range(unique_chars, len(barcode)+1):
        solution = ["?" for j in range(i)]
        for j in range(0, len(barcode)):
            char = barcode[j]
            if char == "?":
                continue

            if solution[j%i] != char and solution[j%i] != "?":
                break

            solution[j%i] = char
        else:
            total += i
            break

print(total)
