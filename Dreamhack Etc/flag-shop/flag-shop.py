from pwn import *
import re

context.log_level = "debug"
r = remote("host3.dreamhack.games", 23030)

for _ in range(50):
    data = r.recvuntil(b">").decode()
    match = re.search(r"(\d)\. flag",data)
    r.sendline(str(match.group(1)).encode())
# print(match.group(1))

r.interactive()
