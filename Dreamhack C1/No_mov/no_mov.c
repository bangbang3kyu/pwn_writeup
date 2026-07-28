__asm__ (
    ".global run_sh\n"
    "run_sh:\n"
    
    "push 0x68732f\n"         
    "push 0x6e69622f\n" 
    "pop rax\n"
    "push rax\n"
    "push rsp\n"
    "pop rdi\n"
    "xor rsi, rsi\n"
    "xor rdx, rdx\n"
    "push 0x3b\n"
    "pop rax\n"
    "syscall\n"
);

void run_sh();

int main() {run_sh();}