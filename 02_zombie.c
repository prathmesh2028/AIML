/* Practical 2: Zombie State Demonstration
 * Child sorts integers and exits immediately; parent sleeps without wait().
 * Because parent hasn't collected child's exit status, child stays 'Z' (defunct). */

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

static void sort(int a[], int n) {
    for (int i = 0; i < n - 1; i++)
        for (int j = 0; j < n - 1 - i; j++)
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
}

int main(void) {
    int n, a[100];
    printf("Enter count and integers: ");
    if (scanf("%d", &n) != 1 || n <= 0 || n > 100) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    fflush(stdout); // Prevent buffered output from duplicating after fork()
    pid_t pid = fork();

    if (pid == 0) {
        sort(a, n);
        printf("Child (PID %d) sorted: ", getpid());
        for (int i = 0; i < n; i++) printf("%d ", a[i]);
        printf("\nChild exiting...\n");
        exit(0); // Child exits immediately -> becomes Zombie until parent waits
    } else if (pid > 0) {
        printf("Parent (PID %d) sleeping without wait()...\n", getpid());
        sleep(2); // Let child finish and enter Zombie state

        char cmd[64];
        snprintf(cmd, sizeof(cmd), "ps -p %d -o pid,ppid,stat,comm", (int)pid);
        system(cmd); // Shows STAT = Z / Z+ (<defunct>)
        sleep(2);
    }
    return 0;
}
