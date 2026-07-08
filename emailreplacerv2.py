import csv
import os

DOMAIN = "result.chris.uk"
REGISTRY_FILE = "email_registry.txt"   # persists generated emails across runs
INPUT_FILE = "input.csv"
OUTPUT_FILE = "output.csv"


def load_registry():
    """Load the set of every email address generated in past runs."""
    if os.path.exists(REGISTRY_FILE):
        with open(REGISTRY_FILE) as f:
            return set(line.strip() for line in f if line.strip())
    return set()


def save_registry(registry):
    with open(REGISTRY_FILE, "w") as f:
        for email in sorted(registry):
            f.write(email + "\n")


def get_field(row, *names):
    """Look up a value from the row regardless of header spacing/case,
    e.g. 'First Name', 'first_name' and 'firstname' all match 'firstname'."""
    normalized = {k.lower().replace(" ", "").replace("_", "")
                          : v for k, v in row.items()}
    for name in names:
        if name in normalized:
            return normalized[name].strip()
    return ""


def make_email(first_name, last_name, registry):
    base = f"{first_name}.{last_name}".lower().replace(" ", "")
    email = f"{base}@{DOMAIN}"
    n = 2
    while email in registry:
        email = f"{base}{n}@{DOMAIN}"
        n += 1
    registry.add(email)
    return email


def main():
    registry = load_registry()

    with open(INPUT_FILE, newline="") as infile, open(OUTPUT_FILE, "w", newline="") as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames + ["email"]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            first_name = get_field(row, "firstname")
            last_name = get_field(row, "lastname")
            row["email"] = make_email(first_name, last_name, registry)
            writer.writerow(row)

    save_registry(registry)
    print(f"Wrote {OUTPUT_FILE}; registry now has {len(registry)} email(s).")


if __name__ == "__main__":
    main()
