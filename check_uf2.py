import struct
with open(".build/fxtwink_yujin_mini_hotswap_vial.uf2", "rb") as f:
    block = f.read(512)
magic0, magic1, flags, target_addr, payload_size, block_no, num_blocks, family_id = struct.unpack("<IIIIIIII", block[0:32])
print(f"Family ID: 0x{family_id:08x}")
print(f"Expected:  0xf35c900d")
print(f"Match: {family_id == 0xf35c900d}")
