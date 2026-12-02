"Autors: Ēriks Laganovskis"
"Datums: 02.12.2026"
"Spēles mērķis: Aprēķināt varoņa dueļa punktus."


vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
rezultats = (speks * veiksme + 10) // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
