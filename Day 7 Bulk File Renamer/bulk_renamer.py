import os

FOLDER = "files_to_rename"

prefix = input("Enter new file prefix: ")

files = os.listdir(FOLDER)

counter = 1

for file in files:

    old_path = os.path.join(FOLDER, file)

    if os.path.isfile(old_path):

        extension = os.path.splitext(file)[1]

        new_name = f"{prefix}_{counter}{extension}"

        new_path = os.path.join(
            FOLDER,
            new_name
        )

        os.rename(old_path, new_path)

        print(
            f"{file} --> {new_name}"
        )

        counter += 1

print("\nAll files renamed successfully!")