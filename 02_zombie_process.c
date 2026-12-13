/*
 * Practical 2: Demonstrate the Zombie State
 *
 * Explanation:
 *   A Zombie (defunct) process is a child process that has finished execution
 *   via exit(), but still has an entry in the process table because its parent
 *   has not yet called wait() to read its exit status.
 *
 *   Here, the child sorts the integers, prints them, and exits immediately.
 *   The parent sleeps without calling wait(), allowing `ps` to show the child
 *   in the 'Z' (<defunct>) state.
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
        /* Child process: sort, display, and terminate immediately */
        bubble_sort(arr, n);
        printf("\n[Child PID: %d, PPID: %d] Sorted integers: ", getpid(), getppid());
        for (int i = 0; i < n; i++) {
            printf("%d ", arr[i]);
        }
        printf("\n[Child PID: %d] Exiting immediately...\n", getpid());
        fflush(stdout);
        free(arr);
        exit(0);
    } else {
        /* Parent process: does NOT call wait() and sleeps */
        free(arr);
        printf("[Parent PID: %d] Created child PID: %d. Sleeping without wait()...\n",
               getpid(), pid);
        fflush(stdout);

        /* Give child time to finish sorting and exit into zombie state */
        sleep(2);

        printf("\n--- Verifying Zombie State using ps ---\n");
        fflush(stdout);
        char cmd[128];
        snprintf(cmd, sizeof(cmd), "ps -p %d -o pid,ppid,stat,comm", (int)pid);
        system(cmd);

        /* Sleep a little longer so ps can also be checked manually if desired */
        sleep(3);
        printf("[Parent PID: %d] Parent exiting now.\n", getpid());
    }

    return 0;
}
