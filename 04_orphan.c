/* Practical 4: Orphan State Demonstration
 * Parent exits without wait(); child sleeps, gets adopted by init/systemd
 * (PPID changes), then sorts and displays the integers. */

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

    fflush(stdout);
    pid_t pid = fork();

    if (pid == 0) {
        printf("Child PID %d | Before parent exits, PPID = %d\n", getpid(), getppid());
        sleep(3); // Wait until parent exits so OS re-parents child

        printf("Child PID %d | After parent exits, PPID = %d (init/systemd)\n", getpid(), getppid());
        sort(a, n);
        printf("Sorted: ");
        for (int i = 0; i < n; i++) printf("%d ", a[i]);
        printf("\n");
        exit(0);
    } else if (pid > 0) {
        sleep(1); // Let child print initial PPID first
        printf("Parent PID %d exiting without wait()...\n", getpid());
        exit(0);
    }
    return 0;
}
