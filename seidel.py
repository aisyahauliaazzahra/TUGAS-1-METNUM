import math

# Fungsi iterasi
def g1A(x, y):
    return (10 - x**2) / y

def g2B(x_new, y):
    return math.sqrt((57 - y) / (3 * x_new))

def metode_seidel(x0, y0, epsilon=0.000001, max_iter=1000):
    print(f"{'i':<5}{'x':>12}{'y':>15}{'deltaX':>15}{'deltaY':>15}")
    print("-" * 62)

    x, y = x0, y0
    for i in range(max_iter):
        # Simpan nilai sebelumnya
        x_old, y_old = x, y

        # Iterasi Seidel: gunakan x_(r+1) saat menghitung y_(r+1)
        try:
            x = g1A(x_old, y_old)
            y = g2B(x, y_old)
        except (ValueError, ZeroDivisionError):
            print(f"\nIterasi dihentikan pada langkah ke-{i} karena hasil tidak terdefinisi (NaN).")
            print("Penyebab: pembagian nol atau akar dari bilangan negatif.")
            return

        # Hitung delta
        delta_x = abs(x - x_old)
        delta_y = abs(y - y_old)

        print(f"{i:<5}{x:>12.6f}{y:>15.6f}{delta_x:>15.6f}{delta_y:>15.6f}")

        # Cek konvergensi
        if delta_x < epsilon and delta_y < epsilon:
            print("\nIterasi berhenti karena konvergen.")
            print(f"Hasil akhir: x = {x:.6f}, y = {y:.6f}, iterasi = {i}")
            return

        # Cek NaN
        if math.isnan(x) or math.isnan(y):
            print(f"\nIterasi dihentikan pada langkah ke-{i} karena hasil NaN (tak terdefinisi).")
            print("Penyebab: pembagian nol atau akar dari bilangan negatif.")
            return

    print("\nIterasi mencapai batas maksimum tanpa konvergensi.")
    print(f"Hasil terakhir: x = {x:.6f}, y = {y:.6f}")

# === Eksekusi program ===
metode_seidel(x0=2.5, y0=4.5)
