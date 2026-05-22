from pathlib import Path

# txtフォルダ内の全てのファイルを読み込む
base_dir = Path(__file__).resolve().parent
txt_dir = base_dir.parent / "txt"

if txt_dir.exists() and txt_dir.is_dir():
    for file_path in sorted(txt_dir.iterdir()):
        if file_path.is_file():
            print(f"--- {file_path.name} ---")
            with open(file_path, "r", encoding="utf-8") as f:
                print(f.read())
else:
    print(f"フォルダが見つかりません: {txt_dir}")



# うるう年を判別する関数
def is_leap_year(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
