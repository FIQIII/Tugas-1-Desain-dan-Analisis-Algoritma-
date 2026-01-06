import pandas as pd

def solve_knapsack_dp(capacity, weights, profits, names):
    n = len(weights)
    # Membuat tabel DP (Memoization Table)
    K = [[0 for x in range(capacity + 1)] for x in range(n + 1)]

    # Mengisi tabel secara Bottom-Up
    for i in range(n + 1):
        for w in range(capacity + 1):
            if i == 0 or w == 0:
                K[i][w] = 0
            elif weights[i-1] <= w:
                # Prinsip Bellman: Max(Ambil, Tidak Ambil)
                K[i][w] = max(profits[i-1] + K[i-1][w-weights[i-1]],  K[i-1][w])
            else:
                # Jika item terlalu berat, ambil nilai dari baris sebelumnya
                K[i][w] = K[i-1][w]

    # Backtracking untuk menelusuri item yang dipilih
    res = K[n][capacity]
    max_val = res
    w = capacity
    selected_items = []

    for i in range(n, 0, -1):
        if res <= 0:
            break
        if res != K[i-1][w]:
            selected_items.append({
                "Nama Alat": names[i-1],
                "Berat (Kg)": weights[i-1],
                "Impact Score": profits[i-1]
            })
            res -= profits[i-1]
            w -= weights[i-1]

    return max_val, selected_items

# --- DATASET CYBERSECURITY ---
M = 25 # Kapasitas Tas (Kg)
items_data = [
    ('Rugged Laptop', 3, 90), ('WiFi Pineapple', 1, 85), ('Lockpick Set', 1, 60),
    ('RFID Cloner', 2, 75), ('Drone Pengintai', 4, 50), ('Kabel LAN 50m', 5, 20),
    ('Signal Jammer', 3, 80), ('Baterai Cadangan', 2, 40), ('Kamera DSLR', 3, 30),
    ('Toolkit Obeng', 4, 25)
]

names = [x[0] for x in items_data]
weights = [x[1] for x in items_data]
profits = [x[2] for x in items_data]

# Eksekusi Algoritma
max_profit, selected_list = solve_knapsack_dp(M, weights, profits, names)

# Output Hasil
print("=== OPTIMASI LOADOUT PENETRATION TESTING ===")
print(f"Total Impact Score    : {max_profit}")
print(f"Total Berat Terpakai  : {sum(item['Berat (Kg)'] for item in selected_list)} Kg")
print("-" * 40)
print("Daftar Peralatan yang Dibawa:")
df = pd.DataFrame(selected_list)
print(df[['Nama Alat', 'Berat (Kg)', 'Impact Score']].to_string(index=False))