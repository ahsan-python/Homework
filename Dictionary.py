import json
import os

DATE_FILE = "2-11-26.json"


def load_dates():
    if os.path.exists(DATE_FILE):
        with open(DATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    return []


def save_dates(data):
    with open(DATE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def enter_new_data():
    new_date = input("New date (DD/MM/YYYY): ").strip()
    data = load_dates()
    data.append(new_date)
    save_dates(data)


def delete_date(target_date):
    data = load_dates()
    if target_date in data:
        data.remove(target_date)
        save_dates(data)
        print(f"Removed '{target_date}'.")
    else:
        print(f"'{target_date}' not found in {DATE_FILE}.")


if __name__ == "__main__":
    enter_new_data()
    # Example removal:
    # delete_date("02/11/2026")
