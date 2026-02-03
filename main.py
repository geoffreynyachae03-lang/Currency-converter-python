def convert_currency():
    print("--- KES Currency Converter ---")
    kes_amount = float(input("Enter amount in Kenyan Shillings (KES): "))
    
    # Example rates (You can update these)
    usd_rate = 0.0077  
    eur_rate = 0.0071
    
    print(f"{kes_amount} KES is approximately:")
    print(f"USD: ${round(kes_amount * usd_rate, 2)}")
    print(f"EUR: €{round(kes_amount * eur_rate, 2)}")

if __name__ == "__main__":
    convert_currency()
