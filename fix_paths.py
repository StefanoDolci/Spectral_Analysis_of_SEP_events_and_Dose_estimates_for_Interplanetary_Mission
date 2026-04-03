"""
Aggiorna tutti i path in NOTEBOOK_FINALE.ipynb per la nuova struttura Tesi_Clean.
Esegui dalla cartella Tesi_Clean:
    python fix_paths.py
"""
import os, shutil

nb_path = "NOTEBOOK_FINALE.ipynb"

with open(nb_path, 'r', encoding='utf-8') as f:
    raw = f.read()

# Nel JSON di un .ipynb le virgolette dentro le stringhe sono escaped come \"
# Quindi i path appaiono come:  \"SEPEM_RDS_v3/...\"  oppure  'CRDB...'

# ============================================================
# TUTTE LE SOSTITUZIONI
# ============================================================
replacements = []

# --- DATI INPUT ---
# Semplici (senza virgolette, appaiono sempre dopo un escaped quote o come parte di path)
replacements += [
    ('SEPEM_RDS_v3/',                       'data/SEPEM_RDS_v3/'),
    ('Simulazioni_SRNIEL/',                 'data/Simulazioni_SRNIEL/'),
    ('Simulazione_SEPEM_Hohmann_Transfer/', 'data/Simulazione_SEPEM_Hohmann_Transfer/'),
    ('File_scaricati_eventiSEP/',           'data/File_scaricati_eventiSEP/'),
]

# Con escaped quotes (come appaiono nel JSON del notebook)
replacements += [
    ('\\"JAN 2005 File/',   '\\"data/JAN 2005 File/'),
    ('\\"OCT 2003 file/',   '\\"data/OCT 2003 file/'),
    ('\\"SEP 2017 File1/',  '\\"data/SEP 2017 File1/'),
    ("'CRDB_BESS_2004.csv'", "'data/CRDB_BESS_2004.csv'"),
    # Simulazione_SEPEM_Hohmann_Transfer senza / (quando appare come r"...")
    ('Simulazione_SEPEM_Hohmann_Transfer\\"', 'data/Simulazione_SEPEM_Hohmann_Transfer\\"'),
]

# --- EXPORT DIRECTORIES ---
export_dirs = [
    "EXPORT_MAY2024_BAND_MODEL_FINAL_2026_usaquesto",
    "EXPORT_MAY2024_ER_MODEL_FINAL_2026_usaquesto",
    "EXPORT_MAY2024_1_1000MeV_ER_energyDependent",
    "EXPORT_MAY2024_1_1000MeV_ER_usaquesto",
    "EXPORT_OCT2021_ER_MODEL_FINAL_usaquesto",
    "EXPORT_SEP2017_FINAL_Phi_Bands_usaquesto",
    "OCT1989_SRNIEL_EXPORT_2026_usaquesto",
    "EXPORT_OCT2021_FINAL_STABLE_usaquesto",
    "OCT2003_Export_finale_2026_usare_questo",
    "JAN2005_Export_finale_2026_usare_questo",
    "FINAL_OCT2003_BAND_EXPORT_FIT_B_withHEPAD",
    "FINAL_OCT2003_BAND_EXPORT_FIT_A_noHEPAD",
    "FINAL_JUL2012_V2.1_EXPORT_usaquesto",
    "EXPORT_SEP2017_FINAL_usaquestooo",
    "SEP2017_spectrum_export_finale_1",
    "EXPORT_MAY2024_FINAL_Phi_Bands",
    "EXPORT_MAY2024_1_1000MeV",
    "AUG1972_SRNIEL_EXPORT",
]
# Gia ordinati dal piu lungo al piu corto per evitare match parziali

for d in export_dirs:
    # Con escaped quotes + / (path: \"NOME/sottocartella\")
    replacements.append((f'\\"{d}/', f'\\"exports/{d}/'))
    # Con escaped quotes chiuse (out_dir: \"NOME\")
    replacements.append((f'\\"{d}\\"', f'\\"exports/{d}\\"'))
    # Con escaped quotes + \\\\ (Windows backslash nel JSON)
    replacements.append((f'\\"{d}\\\\', f'\\"exports/{d}\\\\'))

# ============================================================
# APPLICA
# ============================================================
count_total = 0
print("=== SOSTITUZIONI ===")

for old, new in replacements:
    # Evita doppio prefisso se lo script viene eseguito due volte
    if old == new:
        continue
    c = raw.count(old)
    if c > 0:
        raw = raw.replace(old, new)
        # Mostra versione leggibile
        display_old = old.replace('\\"', '"').replace('\\\\', '\\')
        display_new = new.replace('\\"', '"').replace('\\\\', '\\')
        print(f"  {display_old:55s} -> {display_new:55s}  ({c}x)")
        count_total += c

print(f"\n=== TOTALE: {count_total} sostituzioni ===")

# ============================================================
# VERIFICA RESIDUI
# ============================================================
print("\n=== VERIFICA ===")
residui = 0
for d in export_dirs:
    # Cerca occorrenze di \"NOME che NON hanno exports/ davanti
    pattern = f'\\"{d}'
    idx = 0
    while True:
        idx = raw.find(pattern, idx)
        if idx == -1:
            break
        # Controlla se exports/ e' gia presente prima
        context_before = raw[max(0, idx-10):idx]
        if 'exports/' not in context_before:
            context = raw[max(0,idx-5):idx+len(pattern)+30]
            ctx_clean = context.replace('\\n', ' ').replace('\\', '')
            print(f"  RESIDUO: ...{ctx_clean}...")
            residui += 1
        idx += 1

if residui == 0:
    print("  Tutto OK! Nessun path residuo.")
else:
    print(f"\n  {residui} path residui trovati (potrebbero essere commenti/print, verifica)")

# ============================================================
# SALVA CON BACKUP
# ============================================================
backup_path = nb_path.replace('.ipynb', '_BACKUP.ipynb')
if not os.path.exists(backup_path):
    shutil.copy2(nb_path, backup_path)
    print(f"\nBackup: {backup_path}")

with open(nb_path, 'w', encoding='utf-8') as f:
    f.write(raw)

print(f"Salvato: {nb_path}")
print("\nProssimo passo: Kernel > Restart & Run All")
