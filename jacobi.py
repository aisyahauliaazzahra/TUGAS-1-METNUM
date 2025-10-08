import math

# Fungsi iterasi titik tetap (Jacobi)
def g1A(x, y):
    try:
        return (10 - x**2) / y
    except ZeroDivisionError:
        return float('nan')

def g2B(x, y):
    try:
        val = (57 - y) / (3 * x)
        if val < 0:
            return float('nan')
        return math.sqrt(val)
    except ZeroDivisionError:
        return float('nan')

def metode_jacobi(x0, y0, epsilon=0.000001, max_iter=1000):
    print("=== Metode Iterasi Titik Tetap (Jacobi) ===")
    print("f1(x, y) = x² + x·y - 10 = 0")
    print("f2(x, y) = y + 3·x·y² - 57 = 0\n")
    
    print(f"{'i':>3} {'x':>12} {'y':>15} {'deltaX':>15} {'deltaY':>15}")
    print("-" * 63)

    x, y = x0, y0
    print(f"{0:>3} {x:>12.6f} {y:>15.6f} {0:>15.6f} {0:>15.6f}")

    for i in range(1, max_iter + 1):
        x_new = g1A(x, y)
        y_new = g2B(x, y)

        # Cek apakah hasil valid (tidak NaN)
        if math.isnan(x_new) or math.isnan(y_new):
            print(f"\n Iterasi dihentikan pada langkah ke-{i} karena hasil NaN (tak terdefinisi).")
            print("Penyebab: pembagian nol atau akar dari bilangan negatif.")
            return

        # Hitung delta
        deltaX = abs(x_new - x)
        deltaY = abs(y_new - y)

        print(f"{i:>3} {x_new:>12.6f} {y_new:>15.6f} {deltaX:>15.6f} {deltaY:>15.6f}")

        # Cek kondisi konvergensi
        if deltaX < epsilon or deltaY < epsilon:
            print(f"\nIterasi berhenti (konvergen) pada langkah ke-{i}.")
            print(f"Hasil akhir: x = {x_new:.6f}, y = {y_new:.6f}")
            return

        x, y = x_new, y_new

    print("\n Iterasi mencapai batas maksimum (1000) tanpa konvergen.")

# Jalankan metode Jacobi dengan nilai awal (x0=2.5, y0=4.5)
metode_jacobi(2.5, 4.5)
