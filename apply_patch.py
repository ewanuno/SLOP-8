#!/usr/bin/env python3
"""Makes the SLOP-8 firmware from your own copy of the Alesis MMT-8 ROM, version 1.11.

    python3 apply_patch.py ORIGINAL.bin SLOP-8_3.07.bps SLOP-8_3.07.bin

ORIGINAL.bin is not changed. The result is only written if every check is right."""
import os, sys, zlib

def apply(src, patch):
    if patch[:4] != b'BPS1' or zlib.crc32(patch[:-4]) != int.from_bytes(patch[-4:], 'little'):
        sys.exit('The patch file is damaged. Download it again.')
    pos = 4
    def number():
        nonlocal pos
        value, shift = 0, 1
        while True:
            b = patch[pos]; pos += 1
            value += (b & 127) * shift
            if b & 128: return value
            shift <<= 7; value += shift
    def signed():
        n = number()
        return -(n >> 1) if n & 1 else n >> 1
    size, target = number(), number()
    skip = number(); pos += skip        # an optional description
    if len(src) < size or zlib.crc32(src[:size]) != int.from_bytes(patch[-12:-8], 'little'):
        sys.exit('This is not the MMT-8 ROM version 1.11 that the patch needs.')
    src = src[:size]                    # some copies have a few stray bytes at the end
    out = bytearray(); s = t = 0
    while pos < len(patch) - 12:
        n = number(); kind, n = n & 3, (n >> 2) + 1
        if kind == 0: out += src[len(out):len(out) + n]
        elif kind == 1: out += patch[pos:pos + n]; pos += n
        elif kind == 2: s += signed(); out += src[s:s + n]; s += n
        else:
            t += signed()
            for _ in range(n): out.append(out[t]); t += 1
    if len(out) != target or zlib.crc32(out) != int.from_bytes(patch[-8:-4], 'little'):
        sys.exit('Something went wrong: the result is not right. Nothing was written.')
    return bytes(out)

if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    if os.path.exists(sys.argv[3]): sys.exit('%s exists already. Choose another name.' % sys.argv[3])
    result = apply(open(sys.argv[1], 'rb').read(), open(sys.argv[2], 'rb').read())
    open(sys.argv[3], 'wb').write(result)
    print('OK: %s, %d bytes, EPROM checksum %04X' % (sys.argv[3], len(result), sum(result) & 0xFFFF))
