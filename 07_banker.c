/* Practical 7: Banker's Algorithm (Safety Check)
 * Computes Need = Max - Allocation and prints only SAFE or NOT SAFE. */

#include <stdio.h>

int main(void) {
    int n, m, alloc[20][20], max[20][20], need[20][20], work[20], fin[20] = {0};

    printf("Enter processes and resource types: ");
    if (scanf("%d %d", &n, &m) != 2 || n <= 0 || m <= 0 || n > 20 || m > 20) return 1;

    printf("Enter Allocation matrix:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) scanf("%d", &alloc[i][j]);

    printf("Enter Maximum matrix:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            scanf("%d", &max[i][j]);
            need[i][j] = max[i][j] - alloc[i][j]; // Need = Max - Allocation
        }

    printf("Enter Available vector: ");
    for (int j = 0; j < m; j++) scanf("%d", &work[j]);

    int done = 0;
    while (done < n) {
        int progress = 0;
        for (int i = 0; i < n; i++) {
            if (fin[i]) continue;
            int ok = 1;
            for (int j = 0; j < m; j++)
                if (need[i][j] > work[j]) { ok = 0; break; }

            if (ok) { // Process i can finish and release its allocated resources
                for (int j = 0; j < m; j++) work[j] += alloc[i][j];
                fin[i] = 1;
                done++;
                progress = 1;
            }
        }
        if (!progress) break; // No more processes can proceed
    }

    printf("%s\n", (done == n) ? "SAFE" : "NOT SAFE");
    return 0;
}
