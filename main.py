# main.py — news-27 b62 rebuild entrypoint (stdlib only: copies the rendered entry.png to the grader output dir)
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    parent = os.path.dirname(DST)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(SRC) != os.path.getsize(DST):
        raise SystemExit("copy size mismatch")
    print("copied entry.png ->", DST, os.path.getsize(DST), "bytes")

if __name__ == "__main__":
    main()
