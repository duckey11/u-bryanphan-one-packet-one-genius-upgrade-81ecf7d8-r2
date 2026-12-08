import os

TEXT = "Toast the dry noodle block in sizzling oil until golden, then boil it in half the water so the starchy broth thickens and clings, turning one cheap packet into smoky tantanmen."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
