def rc4(data, key):
    S = list(range(256))
    j = 0

    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    i = 0
    j = 0
    result = bytearray()

    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]

        keystream_byte = S[(S[i] + S[j]) % 256]
        result.append(byte ^ keystream_byte)

    return result


key = b"love"

with open("file.txt", "rb") as f:
    encrypted_data = f.read()

decrypted = rc4(encrypted_data, key)

with open("file.txt", "wb") as f:
    f.write(decrypted)

print("File decrypted successfully!")
