/*
 * Practical 7: Banker's Algorithm (Safety Check)
 *
 * Explanation:
 *   1. Reads number of processes (n) and resource types (m).
 *   2. Reads Allocation (n x m), Maximum (n x m), and Available (1 x m).
 *   3. Computes Need[i][j] = Max[i][j] - Allocation[i][j].
 *   4. Simulates granting resources to any unfinished process whose Need <= Work.
 *   5. Displays only the final verdict: SAFE or NOT SAFE.
 */

#include <stdio.h>
#include <stdbool.h>

#define MAX_P 50
#define MAX_R 50

int main(void) {
    int n, m;
    int alloc[MAX_P][MAX_R], max[MAX_P][MAX_R], need[MAX_P][MAX_R];
    int avail[MAX_R], work[MAX_R];
    bool finish[MAX_P] = {false};

    printf("Enter number of processes: ");
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAX_P) {
        fprintf(stderr, "Invalid number of processes.\n");
        return 1;
    }

    printf("Enter number of resource types: ");
    if (scanf("%d", &m) != 1 || m <= 0 || m > MAX_R) {
        fprintf(stderr, "Invalid number of resource types.\n");
        return 1;
    }

    printf("Enter Allocation matrix (%d x %d):\n", n, m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &alloc[i][j]);
        }
    }

    printf("Enter Maximum matrix (%d x %d):\n", n, m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &max[i][j]);
            need[i][j] = max[i][j] - alloc[i][j];
        }
    }

    printf("Enter Available vector (%d values):\n", m);
    for (int j = 0; j < m; j++) {
        scanf("%d", &avail[j]);
        work[j] = avail[j];
    }

    int completed = 0;
    while (completed < n) {
        bool progressed = false;

        for (int i = 0; i < n; i++) {
            if (!finish[i]) {
                bool can_run = true;
                for (int j = 0; j < m; j++) {
                    if (need[i][j] > work[j]) {
                        can_run = false;
                        break;
                    }
                }

                if (can_run) {
                    for (int j = 0; j < m; j++) {
                        work[j] += alloc[i][j];
                    }
                    finish[i] = true;
                    completed++;
                    progressed = true;
                }
            }
        }

        if (!progressed) {
            break;
        }
    }

    if (completed == n) {
        printf("SAFE\n");
    } else {
        printf("NOT SAFE\n");
    }

    return 0;
}
