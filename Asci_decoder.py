def decode_ascii(encoded_str):
    encoded_str = encoded_str.strip()

    # Cas 1 : séparé par espaces ou virgules (décimal)
    if " " in encoded_str or "," in encoded_str:
        parts = encoded_str.replace(",", " ").split()
        return "".join(chr(int(p)) for p in parts)

    # Cas 2 : chaîne hexadécimale compacte (contient des lettres A-F)
    if any(c in "ABCDEFabcdef" for c in encoded_str):
        # Chaque 2 caractères = 1 octet
        return bytes.fromhex(encoded_str).decode("ascii", errors="replace")

    # Cas 3 : chaîne décimale compacte (ex: "72101108108111")
    decoded = ""
    i = 0
    while i < len(encoded_str):
        # Essaye 3 chiffres (max ASCII 126)
        num = int(encoded_str[i:i+3])
        if num <= 126:
            decoded += chr(num)
            i += 3
        else:
            num = int(encoded_str[i:i+2])
            decoded += chr(num)
            i += 2
    return decoded


# 🔹 Exemple HEXA compact
print(decode_ascii("4C6520666C6167206465206365206368616C6C656E6765206573743A203261633337363438316165353436636436383964356239313237356433323465"))

