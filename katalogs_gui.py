
import tkinter as tk
from tkinter import messagebox
import random  # Pieslēdzam random moduli nejaušai izvēlei

# --- 1. SĀKOTNĒJIE DATI ---
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "vertejums": 8, "statuss": "Pabeigts"}
]


# --- 2. FUNKCIJAS ---

def atjaunot_sarakstu():
    """Notīra Listbox un ielādē aktuālos datus ar kārtas numuru un statusu."""
    saraksta_logs.delete(0, tk.END)

    for nr, ieraksts in enumerate(katalogs, start=1):
        rinda = f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, rinda)


def pievienot_ierakstu():
    """Nolasa ievades laukus, pārbauda datus un pievieno jaunu ierakstu."""
    nosaukums = ievade_nosaukums.get().strip()
    tips = tips_var.get()
    vertejums_teksts = ievade_vertejums.get().strip()
    statuss = statuss_var.get()

    # 1. Tukšu lauku pārbaude
    if nosaukums == "":
        messagebox.showerror("Kļūda", "Nosaukums nedrīkst būt tukšs!")
        return

    # 2. Vērtējuma tipa un robežu pārbaude (0-10)
    try:
        v = int(vertejums_teksts)
        if not (0 <= v <= 10):
            messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumā drīkst ievadīt tikai veselu skaitli!")
        return

    # Pievienojam ierakstu sarakstam
    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "vertejums": v,
        "statuss": statuss
    })

    # Notīra ievades laukus un atiestata izvēlnes
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nosaukums}")


def dzest_izveleto():
    """Izdzēš Listbox sarakstā iezīmēto ierakstu pēc apstiprinājuma."""
    iezimetais = saraksta_logs.curselection()

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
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

    # Pārbaudām, vai plānoto saraksts nav tukšs (lai nenokristu ar IndexError!)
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
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("580x490")
logs.configure(bg="#f0f4f8")
logs.resizable(False, False)


# --- 4. VIRSRAKSTS (Label + pack) ---
virsraksts = tk.Label(
    logs,
    text="Filmu un spēļu katalogs",
    font=("Arial", 15, "bold"),
    bg="#2b579a",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)


# --- 5. SARAKSTS (Listbox) ---
saraksta_logs = tk.Listbox(
    logs,
    width=66,
    height=9,
    font=("Courier New", 10),
    selectbackground="#2b579a"
)
saraksta_logs.pack(pady=12)


# --- 6. IEVADES FORMA (Frame + .grid()) ---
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


# --- 7. POGU RINDA (Frame + .grid()) ---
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


# --- 8. SĀKUMA IELĀDE UN LOGA PALAIŠANA ---
atjaunot_sarakstu()
logs.mainloop()