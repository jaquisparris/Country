# Author: Jaquis Parris
# Course Number: CIS 261
# Lab Title: Country

def display_menu():
    print("\n=== Country Dictionary Menu ===")
    print("1. View a country")
    print("2. Add a country")
    print("3. Delete a country")
    print("4. Exit")

def prepopulate_countries():
    return {
        "US": "United States",
        "JP": "Japan",
        "FR": "France"
    }

def view_country(country_dict):
    print("\nAvailable Country Keys:")
    for key in country_dict:
        print(f"- {key}")
    user_key = input("Enter a country key to view: ").upper()
    if user_key in country_dict:
        print(f"{user_key}: {country_dict[user_key]}")
    else:
        print("Invalid key. No country found.")

def add_country(country_dict):
    new_key = input("Enter new country key: ").upper()
    if new_key in country_dict:
        print("Key already exists. Cannot add.")
    else:
        new_name = input("Enter country name: ")
        country_dict[new_key] = new_name
        print(f"{new_key}: {new_name} added.")

def delete_country(country_dict):
    del_key = input("Enter country key to delete: ").upper()
    if del_key in country_dict:
        removed = country_dict.pop(del_key)
        print(f"{del_key}: {removed} deleted.")
    else:
        print("Invalid key. No country deleted.")

def main():
    countries = prepopulate_countries()
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            view_country(countries)
        elif choice == "2":
            add_country(countries)
        elif choice == "3":
            delete_country(countries)
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid command. Please try again.")

if __name__ == "__main__":
    main()

