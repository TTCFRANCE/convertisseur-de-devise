while True:
    print("Convertir de € vers :")
    print("1 - USD")
    print("2 - GBP")
    print("3 - JPY")
    print("4 - CHF")
    print("5 - CAD")
    print("6 - AUD")

    devise_choisie = {
        "1": "USD",
        "2": "GBP",
        "3": "JPY",
        "4": "CHF",
        "5": "CAD",
        "6": "AUD"
    }

    taux_change = {
        "USD": 1.08,
        "GBP": 0.88,
        "JPY": 145.50,
        "CHF": 0.99,
        "CAD": 1.43,
        "AUD": 1.63
    }

    try:
        montant_euro = float(input("Montant : "))
    except ValueError:
        print("Entrée invalide")
        continue
    choix = input("Choisis le numéro de la devise : ")
    devise = devise_choisie[choix]
    montant_converti = montant_euro * taux_change[devise]

    print(f"{montant_euro} € = {montant_converti} {devise}")