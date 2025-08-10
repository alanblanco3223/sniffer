import sys

# Uso: python comparar_logs.py log1.log log2.log
if len(sys.argv) != 3:
    print("Uso: python comparar_logs.py log1.log log2.log")
    sys.exit(1)

log1 = sys.argv[1]
log2 = sys.argv[2]

with open(log1) as f1, open(log2) as f2:
    lines1 = [l.split()[0] for l in f1 if l.strip() and not l.startswith('#')]
    lines2 = [l.split()[0] for l in f2 if l.strip() and not l.startswith('#')]

min_len = min(len(lines1), len(lines2))

print(f"Comparando {min_len} frames...")
print("\nFormato: byte cambiado (posición: log1 -> log2)")

for i in range(min_len):
    if lines1[i] == lines2[i]:
        continue
    print(f"Frame {i}:")
    hex1 = lines1[i]
    hex2 = lines2[i]
    # Divide en bytes
    bytes1 = [hex1[j:j+2] for j in range(0, len(hex1), 2)]
    bytes2 = [hex2[j:j+2] for j in range(0, len(hex2), 2)]
    for j, (b1, b2) in enumerate(zip(bytes1, bytes2)):
        if b1 != b2:
            print(f"  Byte {j}: {b1} -> {b2}")
    print()
