/*
 * Practical 4: Demonstrate the Orphan State
 *
 * Explanation:
 *   An Orphan process is a child process whose parent terminates before the
 *   child finishes. The OS kernel automatically re-parents (adopts) the orphan
 *   child to init (PID 1) or the nearest systemd user subreaper.
 *
 *   Here, the child prints its PPID before the parent exits, sleeps so the
 *   parent can terminate without wait(), and then prints its new PPID before
 *   sorting and displaying the integers.
 */

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>

static void bubble_sort(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (arr[j] > arr[j + 1]) {
                int tmp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = tmp;
            }
        }
    }
}

int main(void) {
    int n;
    printf("Enter number of integers: ");
    if (scanf("%d", &n) != 1 || n <= 0) {
        fprintf(stderr, "Invalid count.\n");
        return 1;
    }

    int *arr = malloc((size_t)n * sizeof(int));
    if (!arr) {
        perror("malloc");
        return 1;
    }

    printf("Enter %d integers: ", n);
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &arr[i]) != 1) {
            fprintf(stderr, "Invalid integer input.\n");
            free(arr);
            return 1;
        }
    }

    fflush(stdout);
    pid_t pid = fork();

    if (pid < 0) {
        perror("fork");
        free(arr);
        return 1;
    } else if (pid == 0) {
        /* Child process */
        printf("[Child PID: %d] Before parent terminates, PPID = %d\n",
               getpid(), getppid());
        fflush(stdout);

        /* Sleep until parent exits and kernel re-parents child */
        sleep(3);

        printf("\n[Child PID: %d] After parent terminates, PPID = %d (adopted by init/systemd)\n",
               getpid(), getppid());

        bubble_sort(arr, n);
        printf("[Child PID: %d] Sorted integers: ", getpid());
        for (int i = 0; i < n; i++) {
            printf("%d ", arr[i]);
        }
        printf("\n");
        fflush(stdout);
        free(arr);
        exit(0);
    } else {
        /* Parent process: allow child to print initial PPID, then exit without wait() */
        free(arr);
        sleep(1);
        printf("[Parent PID: %d] Terminating immediately without wait()...\n", getpid());
        fflush(stdout);
        exit(0);
    }

    return 0;
}
