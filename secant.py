import math
import numpy as np

# === Definisi fungsi ===
def f1(x, y):
    return x**2 + x*y - 10

def f2(x, y):
    return y + 3*x*y**2 - 57

# === Metode Secant ===
def metode_secant(x0, y0, x1, y1, epsilon=0.000001, max_iter=1000):
    print("=== Metode Secant ===")
    print("f1(x, y) = x² + x·y - 10 = 0")
    print("f2(x, y) = y + 3x·y² - 57 = 0")
    print(f"Tebakan awal: (x₀, y₀) = ({x0}, {y0}), (x₁, y₁) = ({x1}, {y1})\n")
    print(f"{'i':<5}{'x':>12}{'y':>15}{'deltaX':>15}{'deltaY':>15}")
    print("-" * 62)

    # Inisialisasi nilai awal
    x_prev, y_prev = x0, y0
    x, y = x1, y1

    for i in range(max_iter):
        try:
            # Hitung fungsi di dua titik terakhir
            f1_prev, f2_prev = f1(x_prev, y_prev), f2(x_prev, y_prev)
            f1_curr, f2_curr = f1(x, y), f2(x, y)

            # Hindari pembagian nol
            denom_x = f1_curr - f1_prev
            denom_y = f2_curr - f2_prev
            if denom_x == 0 or denom_y == 0:
                print(f"\nIterasi dihentikan pada langkah ke-{i} karena pembagi nol.")
                return

            # Rumus metode Secant (aproksimasi turunan)
            x_new = x - f1_curr * (x - x_prev) / denom_x
            y_new = y - f2_curr * (y - y_prev) / denom_y

        except (ValueError, ZeroDivisionError):
            print(f"\nIterasi dihentikan pada langkah ke-{i} karena hasil tidak terdefinisi (NaN).")
            return

        # Hitung delta
        delta_x = abs(x_new - x)
        delta_y = abs(y_new - y)

        print(f"{i:<5}{x_new:>12.6f}{y_new:>15.6f}{delta_x:>15.6f}{delta_y:>15.6f}")

        # Cek konvergensi
        if delta_x < epsilon and delta_y < epsilon:
            print("\nIterasi berhenti karena konvergen.")
            print(f"Hasil akhir: x = {x_new:.6f}, y = {y_new:.6f}, iterasi = {i}")
            return

        # Cek NaN
        if math.isnan(x_new) or math.isnan(y_new):
            print(f"\nIterasi dihentikan pada langkah ke-{i} karena hasil NaN (tak terdefinisi).")
            print("Penyebab: pembagian nol atau operasi tidak valid.")
            return

        # Geser nilai untuk iterasi berikutnya
        x_prev, y_prev = x, y
        x, y = x_new, y_new

    print("\nIterasi mencapai batas maksimum tanpa konvergensi.")
    print(f"Hasil terakhir: x = {x:.6f}, y = {y:.6f}")

# === Eksekusi program ===
# Dua tebakan awal dibutuhkan untuk metode Secant
metode_secant(x0=2.5, y0=4.5, x1=2.6, y1=4.4)
