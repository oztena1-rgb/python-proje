from pathlib import Path

path = Path(r"C:\Users\Aozte\OneDrive\Belgeler\OneNote Not Defterleri\pi_digits.txt")
contents = path.read_text()
contents = contents.rstrip()
print(contents)
