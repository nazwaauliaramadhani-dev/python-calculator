angka1 = float (input("angka pertama: "))
operator = input ("Operator (+, -, *, /): ")
angka2 = float (input("angka kedua: "))

if operator == "+":
    hasil = angka1 + angka2

elif operator == "-":
    hasil = angka1 - angka2

elif operator == "*":
    hasil = angka1 * angka2

elif operator == "/":
    hasil = angka1/angka2

else:
    hasil = "operator tidak dikenal"

print("Hasil: ", hasil)
