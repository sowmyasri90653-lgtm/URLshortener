"""
main.py
Run this file in IDLE to use the URL Shortener
"""

import db
import utils

def print_menu():
    print("\n--- URL Shortener ---")
    print("1. Shorten a URL")
    print("2. Expand a short URL")
    print("3. List all URLs")
    print("0. Exit")

def shorten_url():
    original = input("Enter original URL: ").strip()
    short = utils.generate_short()
    try:
        db.add_url(short, original)
        print(f"Short URL: {short}")
    except Exception as e:
        print("Error: Could not save URL.", e)

def expand_url():
    short = input("Enter short URL: ").strip()
    original = db.get_original(short)
    if original:
        print(f"Original URL: {original}")
    else:
        print("Short URL not found.")

def list_all():
    urls = db.list_urls()
    if not urls:
        print("No URLs stored.")
        return
    print("Short URL | Original URL")
    print("------------------------")
    for short, original in urls:
        print(f"{short} | {original}")

def main():
    db.init_db()
    while True:
        print_menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            shorten_url()
        elif choice == "2":
            expand_url()
        elif choice == "3":
            list_all()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
