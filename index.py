import os
import base64

# ==============================================================================
# TABEL STANDAR DES (FIPS 46-3)
# ==============================================================================

IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17,  9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41,  9, 49, 17, 57, 25
]

E = [
    32,  1,  2,  3,  4,  5,
     4,  5,  6,  7,  8,  9,
     8,  9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32,  1
]

P = [
    16,  7, 20, 21,
    29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2,  8, 24, 14,
    32, 27,  3,  9,
    19, 13, 30,  6,
    22, 11,  4, 25
]

PC1 = [
    57, 49, 41, 33, 25, 17,  9,
     1, 58, 50, 42, 34, 26, 18,
    10,  2, 59, 51, 43, 35, 27,
    19, 11,  3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
     7, 62, 54, 46, 38, 30, 22,
    14,  6, 61, 53, 45, 37, 29,
    21, 13,  5, 28, 20, 12,  4
]

PC2 = [
    14, 17, 11, 24,  1,  5,
     3, 28, 15,  6, 21, 10,
    23, 19, 12,  4, 26,  8,
    16,  7, 27, 20, 13,  2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32
]

SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

S_BOXES = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
    ],
    # S7
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]
    ]
]


# ==============================================================================
# UTILITAS LOGGER (CLI + FILE TXT BERSAMAAN)
# ==============================================================================

class DualLogger:
    def __init__(self, filename="hasil_des.txt"):
        self.filename = filename

    def reset_file(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write("")

    def log(self, text=""):
        print(text)
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(str(text) + "\n")


# ==============================================================================
# FUNGSI BANTU BIT, HEX, PADDING, DAN PERMUTASI
# ==============================================================================

def group_bits(bit_str, size=4):
    return " ".join(bit_str[i:i + size] for i in range(0, len(bit_str), size))

def bytes_to_bin(data_bytes):
    return "".join(f"{b:08b}" for b in data_bytes)

def bin_to_bytes(bit_str):
    return bytes(int(bit_str[i:i + 8], 2) for i in range(0, len(bit_str), 8))

def bin_to_hex(bit_str):
    return "".join(f"{int(bit_str[i:i + 4], 2):X}" for i in range(0, len(bit_str), 4))

def permute(bit_str, table):
    return "".join(bit_str[idx - 1] for idx in table)

def left_shift(bit_str, shifts):
    return bit_str[shifts:] + bit_str[:shifts]

def xor_bits(b1, b2):
    return "".join("1" if x != y else "0" for x, y in zip(b1, b2))

def zero_pad_if_needed(data_bytes, block_size=8):
    """Hanya menambah byte 0x00 jika panjang data BUKAN kelipatan 8 byte."""
    rem = len(data_bytes) % block_size
    if rem == 0:
        return data_bytes, 0
    pad_len = block_size - rem
    return data_bytes + (b"\x00" * pad_len), pad_len

def format_ascii_safe(data_bytes):
    """Menampilkan karakter Latin-1 (1 byte = 1 karakter) dan menandai karakter kontrol."""
    chars = []
    for b in data_bytes:
        if 32 <= b <= 126 or b >= 160:
            chars.append(chr(b))
        else:
            chars.append(f"[0x{b:02X}]")
    return "".join(chars)

def log_rincian_byte(data_bytes, label, logger):
    logger.log(f"\nRincian Konversi Per Byte ({label} - Total {len(data_bytes)} Byte / Karakter):")
    logger.log("  Byte | Desimal | Hex | Biner (8-Bit) | Karakter ASCII")
    logger.log("  -----+---------+-----+---------------+---------------")
    for idx, b in enumerate(data_bytes, start=1):
        ch_display = chr(b) if (32 <= b <= 126 or b >= 160) else f"(kontrol 0x{b:02X})"
        logger.log(f"  {idx:4d} | {b:7d} | {b:02X}  | {b:08b}      | {ch_display}")


# ==============================================================================
# TAHAP 1: PEMBANGKITAN KUNCI (KEY SCHEDULE K1 - K16)
# ==============================================================================

def input_dan_proses_kunci(logger):
    print("\n" + "=" * 72)
    print("INISIALISASI KUNCI DES 64-BIT")
    print("=" * 72)
    print("Pilih format input kunci:")
    print("  1. ASCII (tepat 8 karakter = 64 bit)")
    print("  2. Hexadecimal (tepat 16 digit hex = 64 bit)")

    while True:
        fmt = input("Pilihan format kunci (1/2): ").strip()
        if fmt == "1":
            raw_key = input("Masukkan kunci ASCII (8 karakter): ")
            try:
                key_bytes = raw_key.encode("latin-1")
            except UnicodeEncodeError:
                print("[!] Karakter kunci harus ASCII standar (1 byte per karakter). Coba lagi.\n")
                continue
            if len(key_bytes) != 8:
                print(f"[!] Kunci harus tepat 8 karakter (saat ini {len(key_bytes)} karakter). Coba lagi.\n")
                continue
            key_label = f"ASCII: '{raw_key}' | Hex: {key_bytes.hex().upper()}"
            break
        elif fmt == "2":
            raw_hex = input("Masukkan kunci Hexadecimal (16 digit): ").strip().replace(" ", "")
            if len(raw_hex) != 16:
                print(f"[!] Kunci Hex harus tepat 16 digit (saat ini {len(raw_hex)} digit). Coba lagi.\n")
                continue
            try:
                key_bytes = bytes.fromhex(raw_hex)
                key_label = f"Hex: {key_bytes.hex().upper()}"
                break
            except ValueError:
                print("[!] Format Hexadecimal tidak valid. Coba lagi.\n")
        else:
            print("[!] Pilihan tidak valid. Ketik 1 atau 2.\n")

    logger.reset_file()

    logger.log("=" * 78)
    logger.log("DETAIL PROSES PEMBANGKITAN KUNCI (DES 64-BIT KEY SCHEDULE)")
    logger.log("=" * 78)
    logger.log(f"Kunci Utama        : {key_label}")

    key_bin64 = bytes_to_bin(key_bytes)
    logger.log(f"Biner 64-bit       : {group_bits(key_bin64, 8)}")
    logger.log("                     (Bit ke-8 pada tiap byte adalah bit paritas yang dibuang PC-1)")

    key_pc1 = permute(key_bin64, PC1)
    c_prev = key_pc1[:28]
    d_prev = key_pc1[28:]

    logger.log("-" * 78)
    logger.log(f"Hasil PC-1 (56-bit): {group_bits(key_pc1, 7)}")
    logger.log(f"C0 (28-bit kiri)   : {group_bits(c_prev, 7)} | Hex: {bin_to_hex(c_prev)}")
    logger.log(f"D0 (28-bit kanan)  : {group_bits(d_prev, 7)} | Hex: {bin_to_hex(d_prev)}")
    logger.log("-" * 78)

    subkeys = []
    for round_num in range(1, 17):
        shift = SHIFT_SCHEDULE[round_num - 1]
        c_curr = left_shift(c_prev, shift)
        d_curr = left_shift(d_prev, shift)
        cd_combined = c_curr + d_curr
        k_round = permute(cd_combined, PC2)
        subkeys.append(k_round)

        logger.log(f"[Putaran Kunci {round_num:02d}] Left Shift = {shift} bit")
        logger.log(f"  C{round_num:02d} (28-bit)      : {group_bits(c_curr, 7)} | Hex: {bin_to_hex(c_curr)}")
        logger.log(f"  D{round_num:02d} (28-bit)      : {group_bits(d_curr, 7)} | Hex: {bin_to_hex(d_curr)}")
        logger.log(f"  C{round_num:02d}D{round_num:02d} (56-bit)   : {group_bits(cd_combined, 7)}")
        logger.log(f"  K{round_num:02d} via PC-2 (48b): {group_bits(k_round, 6)}  | Hex: {bin_to_hex(k_round)}")

        c_prev, d_prev = c_curr, d_curr

    logger.log("=" * 78)
    logger.log(f"[INFO] Detail pembangkitan kunci telah disimpan ke '{logger.filename}'.\n")
    return subkeys, key_label


# ==============================================================================
# TAHAP 2: PROSES SATU BLOK DES 64-BIT (ENKRIPSI & DEKRIPSI)
# ==============================================================================

def proses_satu_blok_des(block_bytes, subkeys, mode, block_index, total_blocks, logger):
    is_encrypt = (mode == "ENKRIPSI")
    round_keys = subkeys if is_encrypt else list(reversed(subkeys))
    key_indices = list(range(1, 17)) if is_encrypt else list(range(16, 0, -1))

    block_bin = bytes_to_bin(block_bytes)
    logger.log("\n" + "#" * 78)
    logger.log(f"BLOK {block_index}/{total_blocks} - PROSES {mode}")
    logger.log("#" * 78)
    logger.log(f"Input Blok (Hex)   : {block_bytes.hex().upper()}")
    logger.log(f"Input Blok (64-bit): {group_bits(block_bin, 8)}")

    # 1. Initial Permutation (IP)
    ip_out = permute(block_bin, IP)
    L_prev = ip_out[:32]
    R_prev = ip_out[32:]

    logger.log(f"Hasil IP (64-bit)  : {group_bits(ip_out, 8)}")
    logger.log(f"L0 (32-bit kiri)   : {group_bits(L_prev, 4)} | Hex: {bin_to_hex(L_prev)}")
    logger.log(f"R0 (32-bit kanan)  : {group_bits(R_prev, 4)} | Hex: {bin_to_hex(R_prev)}")
    logger.log("-" * 78)

    # 2. 16 Putaran Feistel
    for i in range(16):
        r_num = i + 1
        k_idx = key_indices[i]
        k_val = round_keys[i]

        logger.log(f"--- Putaran {r_num:02d} (Menggunakan Subkey K{k_idx:02d}) ---")
        logger.log(f"  L{r_num-1:02d}               : {group_bits(L_prev, 4)} ({bin_to_hex(L_prev)})")
        logger.log(f"  R{r_num-1:02d}               : {group_bits(R_prev, 4)} ({bin_to_hex(R_prev)})")
        logger.log(f"  K{k_idx:02d} (48-bit)      : {group_bits(k_val, 6)} ({bin_to_hex(k_val)})")

        # a. Expansion E (32 -> 48 bit)
        expanded_r = permute(R_prev, E)
        logger.log(f"  E(R{r_num-1:02d}) (48-bit)  : {group_bits(expanded_r, 6)} ({bin_to_hex(expanded_r)})")

        # b. XOR dengan Subkey K
        xor_res = xor_bits(expanded_r, k_val)
        logger.log(f"  E(R) XOR K{k_idx:02d}      : {group_bits(xor_res, 6)} ({bin_to_hex(xor_res)})")

        # c. Substitusi S-Box (48 -> 32 bit)
        sbox_out = ""
        sbox_details = []
        for s_idx in range(8):
            chunk6 = xor_res[s_idx * 6 : (s_idx + 1) * 6]
            row = int(chunk6[0] + chunk6[5], 2)
            col = int(chunk6[1:5], 2)
            val = S_BOXES[s_idx][row][col]
            bits4 = f"{val:04b}"
            sbox_out += bits4
            sbox_details.append(f"S{s_idx+1}[{chunk6}->r{row},c{col}={val}({bits4})]")

        logger.log(f"  Detail S-Box       : {' | '.join(sbox_details[:4])}")
        logger.log(f"                       {' | '.join(sbox_details[4:])}")
        logger.log(f"  Output S-Box (32b) : {group_bits(sbox_out, 4)} ({bin_to_hex(sbox_out)})")

        # d. Permutasi P-Box (32 -> 32 bit)
        p_out = permute(sbox_out, P)
        logger.log(f"  f(R,K) via P-Box   : {group_bits(p_out, 4)} ({bin_to_hex(p_out)})")

        # e. Feistel Swap & XOR
        L_curr = R_prev
        R_curr = xor_bits(L_prev, p_out)

        logger.log(f"  L{r_num:02d} = R{r_num-1:02d}          : {group_bits(L_curr, 4)} ({bin_to_hex(L_curr)})")
        logger.log(f"  R{r_num:02d} = L{r_num-1:02d} XOR f   : {group_bits(R_curr, 4)} ({bin_to_hex(R_curr)})")

        L_prev, R_prev = L_curr, R_curr

    # 3. Pre-Output Swap (R16 || L16) & Final Permutation (IP^-1)
    pre_output = R_prev + L_prev
    final_bin = permute(pre_output, FP)
    final_bytes = bin_to_bytes(final_bin)

    logger.log("-" * 78)
    logger.log(f"Pre-Output R16L16  : {group_bits(pre_output, 8)}")
    logger.log(f"Final Perm (IP^-1) : {group_bits(final_bin, 8)}")
    logger.log(f"Output Blok (Hex)  : {final_bytes.hex().upper()}")
    return final_bytes


# ==============================================================================
# TAHAP 3: INPUT TEKS / FILE & EKSEKUSI MULTI-BLOK
# ==============================================================================

def baca_input_data(mode):
    print("\n" + "-" * 72)
    print(f"SUMBER INPUT UNTUK {mode}")
    print("-" * 72)
    print("Pilih sumber input:")
    print("  1. Ketik langsung di CLI")
    print("  2. Baca dari file .txt yang sudah disiapkan")

    while True:
        src = input("Pilihan sumber (1/2): ").strip()
        if src == "1":
            raw_text = input(f"Masukkan teks/data {mode}: ")
            break
        elif src == "2":
            filepath = input("Masukkan nama/path file .txt (misal: pesan.txt): ").strip()
            if not os.path.isfile(filepath):
                print(f"[!] File '{filepath}' tidak ditemukan. Coba lagi.\n")
                continue
            with open(filepath, "r", encoding="latin-1") as f:
                raw_text = f.read()
            print(f"[OK] Berhasil membaca {len(raw_text)} karakter dari '{filepath}'.")
            break
        else:
            print("[!] Pilihan tidak valid. Ketik 1 atau 2.\n")

    print("\nPilih format data input tersebut:")
    print("  1. ASCII (1 karakter = 1 byte / 8 bit)")
    print("  2. Hexadecimal (2 digit hex = 1 byte / 8 bit)")

    while True:
        fmt = input("Pilihan format data (1/2): ").strip()
        if fmt == "1":
            try:
                return raw_text.encode("latin-1"), "ASCII"
            except UnicodeEncodeError:
                print("[!] Terdapat karakter di luar rentang 1-byte (0-255). Gunakan format Hex atau ASCII standar.\n")
        elif fmt == "2":
            cleaned_hex = "".join(raw_text.split())
            if len(cleaned_hex) == 0 or len(cleaned_hex) % 2 != 0:
                print("[!] Panjang Hexadecimal harus genap dan tidak kosong. Coba lagi.\n")
                continue
            try:
                return bytes.fromhex(cleaned_hex), "HEX"
            except ValueError:
                print("[!] Karakter Hexadecimal tidak valid (hanya boleh 0-9 dan A-F). Coba lagi.\n")
        else:
            print("[!] Pilihan tidak valid. Ketik 1 atau 2.\n")


def jalankan_enkripsi(subkeys, logger):
    data_bytes, fmt = baca_input_data("ENKRIPSI")
    if len(data_bytes) == 0:
        print("[!] Input kosong, proses dibatalkan.")
        return

    # Hanya tambah Zero Padding jika panjang byte TIDAK habis dibagi 8
    padded_bytes, pad_len = zero_pad_if_needed(data_bytes, 8)
    if pad_len == 0:
        pad_info = f"Pas kelipatan 64-bit ({len(data_bytes)} byte = {len(data_bytes)//8} blok, tanpa padding tambahan)"
    else:
        pad_info = f"Ditambah {pad_len} byte 0x00 ({len(data_bytes)} byte -> {len(padded_bytes)} byte)"

    blocks = [padded_bytes[i:i + 8] for i in range(0, len(padded_bytes), 8)]

    logger.log("\n" + "=" * 78)
    logger.log("MULAI PROSES ENKRIPSI DES 64-BIT")
    logger.log("=" * 78)
    logger.log(f"Format Input       : {fmt}")
    logger.log(f"Input Asli (Hex)   : {data_bytes.hex().upper()}")
    logger.log(f"Status Blok/Padding: {pad_info}")
    logger.log(f"Jumlah Blok 64-bit : {len(blocks)} blok")

    cipher_bytes = b""
    for idx, blk in enumerate(blocks, start=1):
        cipher_blk = proses_satu_blok_des(blk, subkeys, "ENKRIPSI", idx, len(blocks), logger)
        cipher_bytes += cipher_blk

    cipher_hex = cipher_bytes.hex().upper()
    cipher_b64 = base64.b64encode(cipher_bytes).decode("ascii")
    cipher_ascii_raw = cipher_bytes.decode("latin-1")
    cipher_ascii_readable = format_ascii_safe(cipher_bytes)

    logger.log("\n" + "=" * 78)
    logger.log(f"HASIL AKHIR ENKRIPSI ({len(cipher_bytes)} BYTE / {len(cipher_bytes)} KARAKTER)")
    logger.log("=" * 78)
    logger.log(f"Ciphertext (Hex)         : {cipher_hex}")
    logger.log(f"Ciphertext (Base64)      : {cipher_b64}")
    logger.log(f"Ciphertext (ASCII Mentah): {cipher_ascii_raw}")
    logger.log(f"Ciphertext (ASCII Aman)  : {cipher_ascii_readable}")
    log_rincian_byte(cipher_bytes, "Ciphertext", logger)
    logger.log(f"\n[INFO] Seluruh detail enkripsi telah ditambahkan ke '{logger.filename}'.\n")


def jalankan_dekripsi(subkeys, logger):
    data_bytes, fmt = baca_input_data("DEKRIPSI")
    if len(data_bytes) == 0 or len(data_bytes) % 8 != 0:
        print(f"[!] Ciphertext DES harus kelipatan 8 byte / 64 bit (saat ini {len(data_bytes)} byte).")
        return

    blocks = [data_bytes[i:i + 8] for i in range(0, len(data_bytes), 8)]

    logger.log("\n" + "=" * 78)
    logger.log("MULAI PROSES DEKRIPSI DES 64-BIT (URUTAN KUNCI K16 -> K01)")
    logger.log("=" * 78)
    logger.log(f"Format Input       : {fmt}")
    logger.log(f"Ciphertext (Hex)   : {data_bytes.hex().upper()}")
    logger.log(f"Jumlah Blok 64-bit : {len(blocks)} blok")

    plain_raw_bytes = b""
    for idx, blk in enumerate(blocks, start=1):
        plain_blk = proses_satu_blok_des(blk, subkeys, "DEKRIPSI", idx, len(blocks), logger)
        plain_raw_bytes += plain_blk

    # Hapus trailing byte 0x00 jika berasal dari zero-padding kalimat panjang
    cleaned_bytes = plain_raw_bytes.rstrip(b"\x00") if plain_raw_bytes.endswith(b"\x00") else plain_raw_bytes
    decoded_text = cleaned_bytes.decode("latin-1")

    logger.log("\n" + "=" * 78)
    logger.log(f"HASIL AKHIR DEKRIPSI ({len(cleaned_bytes)} BYTE / {len(cleaned_bytes)} KARAKTER)")
    logger.log("=" * 78)
    logger.log(f"Plaintext (Hex)    : {cleaned_bytes.hex().upper()}")
    logger.log(f"Plaintext (ASCII)  : {decoded_text}")
    log_rincian_byte(cleaned_bytes, "Plaintext Pulih", logger)
    logger.log(f"\n[INFO] Seluruh detail dekripsi telah ditambahkan ke '{logger.filename}'.\n")


# ==============================================================================
# TAHAP 4: MENU KEY & MENU UTAMA
# ==============================================================================

def menu_key(subkeys, key_label, logger):
    while True:
        print("\n" + "=" * 72)
        print(f"DAFTAR SUBKEY (K01 - K16) | {key_label}")
        print("=" * 72)
        for idx, k in enumerate(subkeys, start=1):
            print(f"  K{idx:02d} : {group_bits(k, 6)}  |  Hex: {bin_to_hex(k)}")
        print("-" * 72)
        print("Pilihan Menu Key:")
        print("  1. Ganti Key (Ulangi input kunci & reset file txt)")
        print("  2. Kembali ke Menu Utama")

        pilihan = input("Pilih (1/2): ").strip()
        if pilihan == "1":
            subkeys, key_label = input_dan_proses_kunci(logger)
            return subkeys, key_label
        elif pilihan == "2":
            return subkeys, key_label
        else:
            print("[!] Pilihan tidak valid. Ketik 1 atau 2.")


def main():
    logger = DualLogger("hasil_des.txt")
    subkeys, key_label = input_dan_proses_kunci(logger)

    while True:
        print("\n" + "=" * 72)
        print("MENU UTAMA - DES 64-BIT")
        print(f"Kunci Aktif: {key_label} | Log File: {logger.filename}")
        print("=" * 72)
        print("  1. Key (Lihat K01-K16 / Ganti Key)")
        print("  2. Enkripsi")
        print("  3. Dekripsi")
        print("  4. Keluar")

        menu = input("Pilih menu (1-4): ").strip()
        if menu == "1":
            subkeys, key_label = menu_key(subkeys, key_label, logger)
        elif menu == "2":
            jalankan_enkripsi(subkeys, logger)
        elif menu == "3":
            jalankan_dekripsi(subkeys, logger)
        elif menu == "4":
            print(f"\nProgram selesai. Seluruh log perhitungan tersimpan di '{logger.filename}'.")
            break
        else:
            print("[!] Pilihan tidak valid. Masukkan angka 1 sampai 4.")


if __name__ == "__main__":
    main()