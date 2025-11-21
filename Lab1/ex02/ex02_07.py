print(" nhap  cac dong van ban (nhap done de ket thuc):")
lines = []
while True: 
    line = input()
    if line.lower() == "done":
        break
    lines.append(line)
    print("cac dong van ban da nhap la:")
    for line in lines:
        print(line.upper())
        