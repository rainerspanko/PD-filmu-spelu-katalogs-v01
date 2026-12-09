# ==============================================================================
# FILMU UN SPĒĻU KATALOGS v0.3 (B variants - Tkinter)
# ==============================================================================

import tkinter as tk
from tkinter import messagebox
import random

# --- 1. SĀKOTNĒJIE DATI ---
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "vertejums": 8, "statuss": "Pabeigts"}
]


# --- 2. FUNKCIJAS ---

def atjaunot_sarakstu():
    """Notīra Listbox un ielādē aktuālos datus (ņem vērā tipa filtru un meklēšanu)."""
    saraksta_logs.delete(0, tk.END)

    mekletais = ievade_meklet.get().strip().lower()
    izveletais_filtrs = filtra_tips_var.get()
    atrasto_skaits = 0

    for nr, ieraksts in enumerate(katalogs, start=1):
        # 1. Pārbaudām tipa filtru ("Visi", "Filma" vai "Spēle")
        if izveletais_filtrs != "Visi" and ieraksts["tips"] != izveletais_filtrs:
            continue

        # 2. Pārbaudām meklējamo tekstu nosaukumā (ar .lower() un in)
        if mekletais != "" and mekletais not in ieraksts["nosaukums"].lower():
            continue

        rinda = f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, rinda)
        atrasto_skaits += 1

    # Ja pēc filtra vai meklēšanas nekas nav atrasts, parādām ziņojumu
    if atrasto_skaits == 0:
        saraksta_logs.insert(tk.END, "Nekas netika atrasts")


def notirit_filtru():
    """Atiestata meklēšanas lauku un tipa filtru uz sākuma stāvokli."""
    ievade_meklet.delete(0, tk.END)
    filtra_tips_var.set("Visi")
    atjaunot_sarakstu()


def pievienot_ierakstu():
    """Nolasa ievades laukus, pārbauda datus un pievieno jaunu ierakstu."""
    nosaukums = ievade_nosaukums.get().strip()
    tips = tips_var.get()
    vertejums_teksts = ievade_vertejums.get().strip()
    statuss = statuss_var.get()

    if nosaukums == "":
        messagebox.showerror("Kļūda", "Nosaukums nedrīkst būt tukšs!")
        return

    try:
        v = int(vertejums_teksts)
        if not (0 <= v <= 10):
            messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumā drīkst ievadīt tikai veselu skaitli!")
        return

    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "vertejums": v,
        "statuss": statuss
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")

    notirit_filtru()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nosaukums}")


def dzest_izveleto():
    """Izdzēš Listbox sarakstā iezīmēto ierakstu pēc apstiprinājuma."""
    iezimetais = saraksta_logs.curselection()

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return

    if filtra_tips_var.get() != "Visi" or ievade_meklet.get().strip() != "":
        messagebox.showinfo("Padoms", "Lai dzēstu ierakstu, vispirms notīri filtru (nospied 'Rādīt visus')!")
        return

    if len(katalogs) == 0:
        return

    indekss = iezimetais[0]
    nosaukums = katalogs[indekss]["nosaukums"]

    if messagebox.askyesno("Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        atjaunot_sarakstu()


def ieteikt_sovakar():
    """Izfiltrē tikai 'Plānots' ierakstus un iesaka vienu nejaušu."""
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)

    if not planotie:
        messagebox.showinfo("Ieteikums", "Sarakstā nav neviena plānota ieraksta! Pievieno kādu ar statusu 'Plānots'.")
        return

    izvele = random.choice(planotie)
    messagebox.showinfo(
        "Ieteikums šovakaram",
        f"Šovakar iesaku: {izvele['nosaukums']} ({izvele['tips']})!"
    )


# --- 3. GALVENĀ LOGA IESTATĪJUMI ---
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.3")
logs.geometry("600x540")
logs.configure(bg="#f0f4f8")
logs.resizable(False, False)


# --- 4. VIRSRAKSTS ---
virsraksts = tk.Label(
    logs,
    text="Filmu un spēļu katalogs",
    font=("Arial", 15, "bold"),
    bg="#2b579a",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)


# --- 5. MEKLĒŠANAS UN FILTRĒŠANAS JOSLA (Frame + .grid()) ---
filtra_ramis = tk.Frame(logs, bg="#f0f4f8")
filtra_ramis.pack(pady=(10, 4))

tk.Label(filtra_ramis, text="Meklēt:", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=4)
ievade_meklet = tk.Entry(filtra_ramis, width=20, font=("Arial", 10))
ievade_meklet.grid(row=0, column=1, padx=4)

filtra_tips_var = tk.StringVar(value="Visi")
filtra_izvelne = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle")
filtra_izvelne.config(width=8)
filtra_izvelne.grid(row=0, column=2, padx=4)

tk.Button(
    filtra_ramis,
    text="Meklēt",
    bg="#2b579a",
    fg="white",
    font=("Arial", 9, "bold"),
    command=atjaunot_sarakstu
).grid(row=0, column=3, padx=4)

tk.Button(
    filtra_ramis,
    text="Rādīt visus",
    bg="#607d8b",
    fg="white",
    font=("Arial", 9, "bold"),
    command=notirit_filtru
).grid(row=0, column=4, padx=4)


# --- 6. SARAKSTS (Listbox) ---
saraksta_logs = tk.Listbox(
    logs,
    width=68,
    height=9,
    font=("Courier New", 10),
    selectbackground="#2b579a"
)
saraksta_logs.pack(pady=8)


# --- 7. IEVADES FORMA (Frame + .grid()) ---
formas_ramis = tk.Frame(logs, bg="#f0f4f8")
formas_ramis.pack(pady=5)

# 0. rinda: Nosaukums
tk.Label(formas_ramis, text="Nosaukums:", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=0, column=0, sticky="w", padx=8, pady=4
)
ievade_nosaukums = tk.Entry(formas_ramis, width=30, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=8, pady=4)

# 1. rinda: Tips (OptionMenu)
tk.Label(formas_ramis, text="Tips:", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=1, column=0, sticky="w", padx=8, pady=4
)
tips_var = tk.StringVar(value="Filma")
tips_izvelne = tk.OptionMenu(formas_ramis, tips_var, "Filma", "Spēle")
tips_izvelne.config(width=12)
tips_izvelne.grid(row=1, column=1, sticky="w", padx=8, pady=4)

# 2. rinda: Vērtējums (0-10)
tk.Label(formas_ramis, text="Vērtējums (0-10):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=2, column=0, sticky="w", padx=8, pady=4
)
ievade_vertejums = tk.Entry(formas_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=2, column=1, sticky="w", padx=8, pady=4)

# 3. rinda: Statuss (OptionMenu)
tk.Label(formas_ramis, text="Statuss:", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=3, column=0, sticky="w", padx=8, pady=4
)
statuss_var = tk.StringVar(value="Plānots")
statuss_izvelne = tk.OptionMenu(formas_ramis, statuss_var, "Pabeigts", "Plānots")
statuss_izvelne.config(width=12)
statuss_izvelne.grid(row=3, column=1, sticky="w", padx=8, pady=4)


# --- 8. POGU RINDA (Frame + .grid()) ---
pogu_ramis = tk.Frame(logs, bg="#f0f4f8")
pogu_ramis.pack(pady=15)

tk.Button(
    pogu_ramis,
    text="Pievienot",
    bg="#2e7d32",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=pievienot_ierakstu
).grid(row=0, column=0, padx=6)

tk.Button(
    pogu_ramis,
    text="Dzēst izvēlēto",
    bg="#c62828",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14,
    command=dzest_izveleto
).grid(row=0, column=1, padx=6)

tk.Button(
    pogu_ramis,
    text="Ko skatīties / spēlēt?",
    bg="#1864b9",
    fg="white",
    font=("Arial", 10, "bold"),
    width=20,
    command=ieteikt_sovakar
).grid(row=0, column=2, padx=6)


# --- 9. SĀKUMA IELĀDE UN LOGA PALAIŠANA ---
atjaunot_sarakstu()
logs.mainloop()