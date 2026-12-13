/*
 * Practical 10: SSTF (Shortest Seek Time First) Disk Scheduling
 *
 * Explanation:
 *   Starting from the initial head position, at each step the disk head
 *   selects the pending request with the minimum seek distance
 *   |request - current_head|, services it, and repeats until all requests
 *   are serviced.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <limits.h>

int main(void) {
    int n, head;

    printf("Enter number of disk requests: ");
    if (scanf("%d", &n) != 1 || n <= 0) {
        fprintf(stderr, "Invalid number of requests.\n");
        return 1;
    }

    int *req = malloc((size_t)n * sizeof(int));
    int *order = malloc((size_t)n * sizeof(int));
    bool *visited = calloc((size_t)n, sizeof(bool));
    if (!req || !order || !visited) {
        perror("malloc");
        free(req);
        free(order);
        free(visited);
        return 1;
    }

    printf("Enter disk request queue (%d cylinders from 0 to 199): ", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &req[i]);
    }

    printf("Enter initial head position (0 to 199): ");
    scanf("%d", &head);

    int total_seek = 0;
    for (int step = 0; step < n; step++) {
        int min_dist = INT_MAX;
        int best_idx = -1;

        for (int i = 0; i < n; i++) {
            if (!visited[i]) {
                int dist = abs(req[i] - head);
                if (dist < min_dist) {
                    min_dist = dist;
                    best_idx = i;
                }
            }
        }

        visited[best_idx] = true;
        order[step] = req[best_idx];
        total_seek += min_dist;
        head = req[best_idx];
    }

    printf("\nOrder in which requests are serviced: ");
    for (int i = 0; i < n; i++) {
        printf("%d", order[i]);
        if (i < n - 1) {
            printf(" -> ");
        }
    }
    printf("\nTotal Seek Distance: %d cylinders\n", total_seek);

    free(req);
    free(order);
    free(visited);
    return 0;
}
