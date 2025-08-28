# Program menghitung BMI dan menentukan kategorinya

# Input berat badan (kg) dan tinggi badan (m)
berat = float(input("Masukkan berat badan (kg): "))
tinggi = float(input("Masukkan tinggi badan (m): "))

# Hitung BMI
bmi = berat / (tinggi ** 2)

print(f"\nBMI Anda adalah: {bmi:.2f}")

# Tentukan kategori BMI dengan if, elif, else + nested condition
if bmi < 18.5:
    kategori = "Kurus (Underweight)"
elif bmi >= 18.5 and bmi < 24.9:
    if bmi < 23:
        kategori = "Normal (Ideal)"
    else:
        kategori = "Normal" \
        ""
elif bmi >= 25 and bmi < 29.9:
    kategori = "Overweight (Kelebihan Berat Badan)"
else:
    if bmi >= 30 and bmi < 34.9:
        kategori = "Obesitas Kelas I"
    elif bmi >= 35 and bmi < 39.9:
        kategori = "Obesitas Kelas II"
    else:
        kategori = "Obesitas Kelas III (Berat)"

# Output kategori
print("Kategori BMI:", kategori)
