from os import chmod, environ, listdir, makedirs, path, unlink
from shutil import rmtree

LINE = "Day nine without water: tell the cactus I died as I lived — dramatically, three feet from a watering can you bought for decoration."

def clear_contents(folder):
    for entry in sorted(listdir(folder)):
        target = path.join(folder, entry)
        if path.isdir(target) and not path.islink(target):
            rmtree(target)
        else:
            unlink(target)

def main():
    output_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(output_dir, exist_ok=True)
    clear_contents(output_dir)
    output_path = path.join(output_dir, "output.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(LINE)
        stream.write("\n")
    chmod(output_path, 0o644)

if __name__ == "__main__":
    main()
