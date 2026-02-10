import os
def rename_file(folder):
    try:
        i = 1
        existing = set(os.listdir(folder))
        for name in sorted(existing, key=str.lower):
            old_path = os.path.join(folder, name)
            if os.path.isfile(old_path):
                while True:
                    new_name = f"new_file_{i}.txt"
                    new_path = os.path.join(folder, new_name)
                    if new_name not in existing:
                        os.rename(old_path, new_path)
                        i += 1
                        existing.add(new_name)
                        break
                    i += 1
                print(name)
    except FileNotFoundError:
        print("No file with specified name was found.")
folder_name = "files"
rename_file(folder_name)    