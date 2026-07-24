from pwn import *
import re
context.log_level = 'debug'
# p = process("./chall")
r = remote("host3.dreamhack.games", 23777)
for _ in range(50):
    data = r.recvuntil(b"=")
    numbers = re.findall(r'\d+', data.decode())

    a = int(numbers[0])
    b = int(numbers[1])
    r.sendline(str(a+b).encode())

r.interactive()
