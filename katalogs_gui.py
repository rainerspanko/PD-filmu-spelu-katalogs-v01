import tkinter as tk
from tkinter import messagebox, simpledialog
import random

# Sākotnējie dati sarakstā ar vārdnīcām
katalogs = [
    {"nosaukums": "Viens pats mājās", "tips": "Filma", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Grinčs", "tips": "Filma", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "Polārais ekspresis", "tips": "Filma", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Steep (Ziemas sports)", "tips": "Spēle", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "Spider-Man: Miles Morales", "tips": "Spēle", "vertejums": 0, "statuss": "Plānots"}
]

# Ziemassvētku dizaina krāsas
BG_SARKANS = "#4a0e12"
BG_TUMSI_SARKANS = "#2b070a"
BG_LAUKS = "#66151b"
TUMSI_ZALS = "#14452f"
ZELTA_AKCENTS = "#d4af37"
FG_GAISS = "#fdfbf7"

# Saraksta pārlādēšana un meklēšanas/tipa filtri
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    mekletais = ievade_meklet.get().strip().lower()
    filtrs = filtra_tips_var.get()
    atrasti = 0
    for nr, ieraksts in enumerate(katalogs, start=1):
        if filtrs != "Visi" and ieraksts["tips"] != filtrs:
            continue
        if mekletais != "" and mekletais not in ieraksts["nosaukums"].lower():
            continue
        rinda = f" {nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, rinda)
        atrasti += 1
    if atrasti == 0:
        saraksta_logs.insert(tk.END, " Nekas netika atrasts")

# Filtru notīrīšana
def notirit_filtru():
    ievade_meklet.delete(0, tk.END)
    filtra_tips_var.set("Visi")
    atjaunot_sarakstu()

# Jauna ieraksta pievienošana ar datu pārbaudi
def pievienot_ierakstu():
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
            messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumā drīkst ievadīt tikai veselu skaitli!")
        return
    katalogs.append({"nosaukums": nosaukums, "tips": tips, "vertejums": v, "statuss": statuss})
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")
    notirit_filtru()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nosaukums}")

# Iezīmētā ieraksta dzēšana
def dzest_izveleto():
    iezimetais = saraksta_logs.curselection()
    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return
    if filtra_tips_var.get() != "Visi" or ievade_meklet.get().strip() != "":
        messagebox.showinfo("Padoms", "Vispirms notīri filtru (nospied 'Rādīt visus')!")
        return
    if len(katalogs) == 0:
        return
    indekss = iezimetais[0]
    nosaukums = katalogs[indekss]["nosaukums"]
    if messagebox.askyesno("Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        atjaunot_sarakstu()

# Statusa nomaiņa uz "Pabeigts" un vērtējuma piešķiršana
def atzimet_ka_pabeigtu():
    iezimetais = saraksta_logs.curselection()
    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return
    if filtra_tips_var.get() != "Visi" or ievade_meklet.get().strip() != "":
        messagebox.showinfo("Padoms", "Vispirms notīri filtru (nospied 'Rādīt visus')!")
        return
    if len(katalogs) == 0:
        return
    indekss = iezimetais[0]
    ieraksts = katalogs[indekss]
    if ieraksts["statuss"] == "Pabeigts":
        messagebox.showinfo("Informācija", f"'{ieraksts['nosaukums']}' jau ir pabeigts!")
        return
    v = simpledialog.askinteger("Vērtējums", f"Ievadi vērtējumu (1–10) par '{ieraksts['nosaukums']}':", minvalue=1, maxvalue=10)
    if v is not None:
        ieraksts["statuss"] = "Pabeigts"
        ieraksts["vertejums"] = v
        atjaunot_sarakstu()
        messagebox.showinfo("Atjaunināts", f"'{ieraksts['nosaukums']}' atzīmēts kā Pabeigts ({v}/10)!")

# Nejaušs ieteikums no plānotajiem ierakstiem
def ieteikt_sovakar():
    planotie = [x for x in katalogs if x["statuss"] == "Plānots"]
    if not planotie:
        messagebox.showinfo("Ieteikums", "Nav neviena plānota ieraksta!")
        return
    izvele = random.choice(planotie)
    messagebox.showinfo("Ziemassvētku ieteikums", f"Šovakar iesaku: {izvele['nosaukums']} ({izvele['tips']})!")

# Kopējā skaita un vidējā vērtējuma aprēķins (ignorējot 0)
def paradit_statistiku():
    kopa = len(katalogs)
    novertetie = [x["vertejums"] for x in katalogs if x["vertejums"] > 0]
    if len(novertetie) > 0:
        vid = round(sum(novertetie) / len(novertetie), 2)
        teksts = f"{vid} / 10 (no {len(novertetie)} novērtētajiem)"
    else:
        teksts = "Nav neviena novērtēta ieraksta"
    messagebox.showinfo("Kataloga statistika", f"Kopējais ierakstu skaits: {kopa}\nVidējais vērtējums: {teksts}")

# Galvenā loga izveide
logs = tk.Tk()
logs.title("Ziemassvētku filmu un spēļu katalogs")
logs.geometry("740x565")
logs.configure(bg=BG_SARKANS)
logs.resizable(False, False)
logs.lift()
logs.attributes("-topmost", True)
logs.after_idle(logs.attributes, "-topmost", False)

# Virsraksts
tk.Label(logs, text="🎄 ZIEMASSVĒTKU FILMU UN SPĒĻU KATALOGS 🎄", font=("Segoe UI", 14, "bold"), bg=TUMSI_ZALS, fg=FG_GAISS, pady=12).pack(fill=tk.X)
tk.Frame(logs, bg=ZELTA_AKCENTS, height=2).pack(fill=tk.X)

# Meklēšanas un filtrēšanas josla
filtra_ramis = tk.Frame(logs, bg=BG_SARKANS)
filtra_ramis.pack(pady=(14, 6))
tk.Label(filtra_ramis, text="Meklēt:", bg=BG_SARKANS, fg=FG_GAISS, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, padx=5)
ievade_meklet = tk.Entry(filtra_ramis, width=22, font=("Segoe UI", 10), bg=BG_LAUKS, fg=FG_GAISS, insertbackground=FG_GAISS, relief="flat")
ievade_meklet.grid(row=0, column=1, padx=5, ipady=3)
filtra_tips_var = tk.StringVar(value="Visi")
filtra_izv = tk.OptionMenu(filtra_ramis, filtra_tips_var, "Visi", "Filma", "Spēle")
filtra_izv.config(bg=BG_LAUKS, fg=FG_GAISS, highlightthickness=0, relief="flat", font=("Segoe UI", 9, "bold"))
filtra_izv.grid(row=0, column=2, padx=5)
tk.Button(filtra_ramis, text="Meklēt", bg=TUMSI_ZALS, fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=3, command=atjaunot_sarakstu).grid(row=0, column=3, padx=4)
tk.Button(filtra_ramis, text="Rādīt visus", bg="#7f1d24", fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=3, command=notirit_filtru).grid(row=0, column=4, padx=4)

# Galvenais saraksta logs
saraksta_logs = tk.Listbox(logs, width=78, height=9, font=("Consolas", 10), bg=BG_TUMSI_SARKANS, fg=FG_GAISS, selectbackground=TUMSI_ZALS, selectforeground=FG_GAISS, relief="flat", highlightthickness=1, highlightbackground=ZELTA_AKCENTS)
saraksta_logs.pack(pady=8)

# Jauna ieraksta ievades lauki
formas_ramis = tk.Frame(logs, bg=BG_SARKANS)
formas_ramis.pack(pady=6)
tk.Label(formas_ramis, text="Nosaukums:", bg=BG_SARKANS, fg=FG_GAISS, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", padx=8, pady=5)
ievade_nosaukums = tk.Entry(formas_ramis, width=32, font=("Segoe UI", 10), bg=BG_LAUKS, fg=FG_GAISS, insertbackground=FG_GAISS, relief="flat")
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=8, pady=5, ipady=3)
tk.Label(formas_ramis, text="Tips:", bg=BG_SARKANS, fg=FG_GAISS, font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w", padx=8, pady=5)
tips_var = tk.StringVar(value="Filma")
tips_izv = tk.OptionMenu(formas_ramis, tips_var, "Filma", "Spēle")
tips_izv.config(bg=BG_LAUKS, fg=FG_GAISS, highlightthickness=0, relief="flat", font=("Segoe UI", 9, "bold"))
tips_izv.grid(row=1, column=1, sticky="w", padx=8, pady=5)
tk.Label(formas_ramis, text="Vērtējums (0-10):", bg=BG_SARKANS, fg=FG_GAISS, font=("Segoe UI", 10, "bold")).grid(row=2, column=0, sticky="w", padx=8, pady=5)
ievade_vertejums = tk.Entry(formas_ramis, width=10, font=("Segoe UI", 10), bg=BG_LAUKS, fg=FG_GAISS, insertbackground=FG_GAISS, relief="flat")
ievade_vertejums.grid(row=2, column=1, sticky="w", padx=8, pady=5, ipady=3)
tk.Label(formas_ramis, text="Statuss:", bg=BG_SARKANS, fg=FG_GAISS, font=("Segoe UI", 10, "bold")).grid(row=3, column=0, sticky="w", padx=8, pady=5)
statuss_var = tk.StringVar(value="Plānots")
statuss_izv = tk.OptionMenu(formas_ramis, statuss_var, "Pabeigts", "Plānots")
statuss_izv.config(bg=BG_LAUKS, fg=FG_GAISS, highlightthickness=0, relief="flat", font=("Segoe UI", 9, "bold"))
statuss_izv.grid(row=3, column=1, sticky="w", padx=8, pady=5)

# Darbību pogu josla
pogu_ramis = tk.Frame(logs, bg=BG_SARKANS)
pogu_ramis.pack(pady=16)
tk.Button(pogu_ramis, text="Pievienot", bg=TUMSI_ZALS, fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", width=11, pady=5, command=pievienot_ierakstu).grid(row=0, column=0, padx=4)
tk.Button(pogu_ramis, text="Atzīmēt pabeigtu", bg="#9e7b18", fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", width=16, pady=5, command=atzimet_ka_pabeigtu).grid(row=0, column=1, padx=4)
tk.Button(pogu_ramis, text="Dzēst izvēlēto", bg="#8b1e24", fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", width=14, pady=5, command=dzest_izveleto).grid(row=0, column=2, padx=4)
tk.Button(pogu_ramis, text="Ko skatīties / spēlēt?", bg="#1d5b40", fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", width=19, pady=5, command=ieteikt_sovakar).grid(row=0, column=3, padx=4)
tk.Button(pogu_ramis, text="Statistika", bg="#7f1d24", fg=FG_GAISS, font=("Segoe UI", 9, "bold"), relief="flat", width=11, pady=5, command=paradit_statistiku).grid(row=0, column=4, padx=4)

# Programmas sākšana
atjaunot_sarakstu()
logs.mainloop()