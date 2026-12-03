import pandas as pd

folder = "data"
kolom = ["model", "fitur", "k", "wssse", "silhouette_kuadrat", "silhouette_euclidean"]

A = pd.read_csv(folder + "/metrik_kmeans.csv")
A["model"], A["fitur"] = "A (3 fitur)", "pm1, pm25, um003"

B = pd.read_csv(folder + "/metrik_pm1_um003.csv")
B = B[B["model"] == "B"].drop(columns=["model"])
B["model"], B["fitur"] = "B (2 fitur)", "pm1, um003"

C = pd.DataFrame([{"k": 2, "wssse": None, "silhouette_kuadrat": None,
                   "silhouette_euclidean": 0.5574,
                   "model": "C (2 fitur)", "fitur": "pm25, um003"}])

nama = {"pm1_log": "D (pm1)", "pm25_log": "E (pm25)", "um003_log": "F (um003)"}
S = pd.read_csv(folder + "/metrik_satu_fitur.csv")
S["model"] = S["fitur"].map(nama)
S["fitur"] = S["fitur"].str.replace("_log", "", regex=False)

metrik = pd.concat([A[kolom], B[kolom], C[kolom], S[kolom]], ignore_index=True)

ringkasan = pd.DataFrame([
    {"model": "A", "fitur": "pm1, pm25, um003", "k": 2, "sil_euclidean": 0.5701, "sil_kuadrat": 0.7538, "wssse": 1209.41, "ari_vs_A": 1.0, "baris_pindah": 0},
    {"model": "B", "fitur": "pm1, um003", "k": 2, "sil_euclidean": 0.5703, "sil_kuadrat": 0.7484, "wssse": 797.48, "ari_vs_A": 0.878, "baris_pindah": 34},
    {"model": "C", "fitur": "pm25, um003", "k": 2, "sil_euclidean": 0.5574, "sil_kuadrat": None, "wssse": None, "ari_vs_A": 0.851, "baris_pindah": None},
    {"model": "D", "fitur": "pm1", "k": 2, "sil_euclidean": 0.6593, "sil_kuadrat": 0.8203, "wssse": 326.38, "ari_vs_A": 0.7336, "baris_pindah": 76},
    {"model": "E", "fitur": "pm25", "k": 2, "sil_euclidean": 0.6073, "sil_kuadrat": 0.7691, "wssse": 383.84, "ari_vs_A": 0.8393, "baris_pindah": None},
    {"model": "F", "fitur": "um003", "k": 2, "sil_euclidean": 0.6241, "sil_kuadrat": 0.7833, "wssse": 337.90, "ari_vs_A": 0.6086, "baris_pindah": None},
])

ari = pd.DataFrame([
    {"pasangan": "B vs A", "ari": 0.878}, {"pasangan": "C vs A", "ari": 0.851},
    {"pasangan": "D vs A", "ari": 0.7336}, {"pasangan": "E vs A", "ari": 0.8393},
    {"pasangan": "F vs A", "ari": 0.6086}, {"pasangan": "D vs E", "ari": 0.8371},
    {"pasangan": "D vs F", "ari": 0.4034}, {"pasangan": "E vs F", "ari": 0.4848},
])

profil = pd.DataFrame([
    {"model": "A", "klaster": 0, "jumlah": 337, "pm1": 11.4, "pm25": 22.3, "um003": 1017},
    {"model": "A", "klaster": 1, "jumlah": 765, "pm1": 37.0, "pm25": 62.2, "um003": 3822},
    {"model": "B", "klaster": 0, "jumlah": 357, "pm1": 12.2, "pm25": 23.5, "um003": 1008},
    {"model": "B", "klaster": 1, "jumlah": 745, "pm1": 37.3, "pm25": 62.7, "um003": 3902},
    {"model": "D", "klaster": 0, "jumlah": 285, "pm1": 9.6, "pm25": 20.0, "um003": 1081},
    {"model": "D", "klaster": 1, "jumlah": 817, "pm1": 36.0, "pm25": 60.4, "um003": 3622},
    {"model": "E", "klaster": 0, "jumlah": 772, "pm1": 37.0, "pm25": 62.1, "um003": 3743},
    {"model": "E", "klaster": 1, "jumlah": 330, "pm1": 10.9, "pm25": 21.7, "um003": 1144},
    {"model": "F", "klaster": 0, "jumlah": 724, "pm1": 37.0, "pm25": 62.3, "um003": 3997},
    {"model": "F", "klaster": 1, "jumlah": 378, "pm1": 14.2, "pm25": 26.4, "um003": 987},
])

silang = pd.DataFrame([
    {"model": "A", "klaster": 0, "bali": 278, "jakarta": 0, "medan": 59},
    {"model": "A", "klaster": 1, "bali": 180, "jakarta": 427, "medan": 158},
    {"model": "B", "klaster": 0, "bali": 305, "jakarta": 0, "medan": 52},
    {"model": "B", "klaster": 1, "bali": 153, "jakarta": 427, "medan": 165},
    {"model": "D", "klaster": 0, "bali": 214, "jakarta": 0, "medan": 71},
    {"model": "D", "klaster": 1, "bali": 244, "jakarta": 427, "medan": 146},
    {"model": "E", "klaster": 0, "bali": 206, "jakarta": 427, "medan": 139},
    {"model": "E", "klaster": 1, "bali": 252, "jakarta": 0, "medan": 78},
    {"model": "F", "klaster": 0, "bali": 103, "jakarta": 424, "medan": 197},
    {"model": "F", "klaster": 1, "bali": 355, "jakarta": 3, "medan": 20},
])

catatan = pd.DataFrame({"catatan": [
    "Data: 1102 baris, 3 kota, 1-20 Oktober 2026. Skema: log1p, StandardScaler(withMean, withStd), KMeans seed 42.",
    "k terbaik dipilih dari silhouette Euclidean, bukan silhouette kuadrat. Silhouette kuadrat bawaan Spark 3.5.3 (squaredEuclidean) melebih-lebihkan nilai 31-38 persen.",
    "WSSSE dan silhouette tidak sebanding antar model dengan jumlah fitur berbeda. Banding sah = ARI dan silang kota.",
    "Model C hanya dihitung pada k=2, sehingga WSSSE dan profilnya tidak tersedia.",
    "Silhouette dihitung in-sample, pada data yang sama dengan fitting.",
    "Cakupan waktu tidak seimbang: Medan 217 jam (mulai 11 Oktober), Jakarta 427, Bali 458.",
    "Percobaan penghilangan outlier belum selesai dieksekusi, jadi tidak dimasukkan.",
]})

with pd.ExcelWriter(folder + "/rekap_percobaan.xlsx", engine="openpyxl") as xl:
    ringkasan.to_excel(xl, sheet_name="Ringkasan", index=False)
    metrik.to_excel(xl, sheet_name="Metrik", index=False)
    profil.to_excel(xl, sheet_name="Profil", index=False)
    silang.to_excel(xl, sheet_name="SilangKota", index=False)
    ari.to_excel(xl, sheet_name="ARI", index=False)
    catatan.to_excel(xl, sheet_name="Catatan", index=False)

print("tersimpan :", folder + "/rekap_percobaan.xlsx")
print("sheet :", 6)
