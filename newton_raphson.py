import math
import numpy as np

# === Definisi fungsi ===
def f1(x, y):
    return x**2 + x*y - 10

def f2(x, y):
    return y + 3*x*y**2 - 57

# === Matriks Jacobian ===
def jacobian(x, y):
    df1dx = 2*x + y
    df1dy = x
    df2dx = 3*y**2
    df2dy = 1 + 6*x*y
    return np.array([[df1dx, df1dy],
                     [df2dx, df2dy]])

# === Metode Newton-Raphson ===
def metode_newton_raphson(x0, y0, epsilon=0.000001, max_iter=1000):

    print(f"{'i':<5}{'x':>12}{'y':>15}{'deltaX':>15}{'deltaY':>15}")
    print("-" * 62)

    x, y = x0, y0
    for i in range(max_iter):
        try:
            # Hitung fungsi dan Jacobian
            F = np.array([f1(x, y), f2(x, y)])
            J = jacobian(x, y)

            # Selesaikan sistem linier J * Δ = -F
            delta = np.linalg.solve(J, -F)

            # Update nilai
            x_new = x + delta[0]
            y_new = y + delta[1]

        except np.linalg.LinAlgError:
            print(f"\nIterasi dihentikan pada langkah ke-{i} karena Jacobian singular (tidak bisa di-invers).")
            return
        except ValueError:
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

        # Update nilai untuk iterasi berikutnya
        x, y = x_new, y_new

    print("\nIterasi mencapai batas maksimum tanpa konvergensi.")
    print(f"Hasil terakhir: x = {x:.6f}, y = {y:.6f}")

# === Eksekusi program ===
metode_newton_raphson(x0=2.5, y0=4.5)
