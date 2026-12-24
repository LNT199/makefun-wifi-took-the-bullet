ENTRY = "I've carried 214 Sunday calls with your mother without dropping one. Tonight she asked about grandchildren. I took the bullet."


def write_entry():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    print(ENTRY)
    write_entry()
