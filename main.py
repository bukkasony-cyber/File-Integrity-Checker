import hashlib
import os

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        for data in iter(lambda: file.read(4096), b""):
            sha256.update(data)

    return sha256.hexdigest()


print("=" * 45)
print("       FILE INTEGRITY CHECKER")
print("=" * 45)

filename = input("\nEnter file path: ")

try:
    current_hash = calculate_hash(filename)
    hash_file = filename + ".sha256"

    if os.path.exists(hash_file):
        with open(hash_file, "r") as file:
            saved_hash = file.read().strip()

        if current_hash == saved_hash:
            print("\nFile Status: NOT MODIFIED")
            print("Integrity: VERIFIED")
        else:
            print("\nFile Status: MODIFIED")
            print("Integrity: FAILED")

    else:
        with open(hash_file, "w") as file:
            file.write(current_hash)

        print("\nBaseline hash saved successfully!")
        print("File Status: ORIGINAL")

except FileNotFoundError:
    print("\nError: File not found!")

except PermissionError:
    print("\nError: Permission denied!")

print("=" * 45)