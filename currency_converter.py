
import requests


def convert_currency():
    print("\n====== CURRENCY CONVERTER ======")

    amount = input("Enter amount: ")

    try:
        amount = float(amount)

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    from_currency = input("From currency (e.g. INR): ").strip().upper()
    to_currency = input("To currency (e.g. USD): ").strip().upper()

    if len(from_currency) != 3 or len(to_currency) != 3:
        print("Enter valid 3-letter currency codes!")
        return

    url = (
        f"https://api.frankfurter.dev/v2/rate/"
        f"{from_currency}/{to_currency}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        rate = data["rate"]

        converted_amount = amount * rate

        print("\n====== CONVERSION RESULT ======")
        print(f"Amount: {amount:.2f} {from_currency}")
        print(f"Exchange Rate: 1 {from_currency} = {rate} {to_currency}")
        print(f"Converted Amount: {converted_amount:.2f} {to_currency}")
        print("Rate Date:", data["date"])

    except requests.HTTPError:
        print("Invalid currency code or rate unavailable!")

    except requests.RequestException:
        print("Network error! Check your internet connection.")

    except (KeyError, ValueError):
        print("Unable to process exchange rate!")


while True:
    convert_currency()

    again = input("\nConvert again? (yes/no): ").strip().lower()

    if again != "yes":
        print("Thank you for using Currency Converter!")
        break
