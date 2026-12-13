/* Practical 10: SSTF (Shortest Seek Time First) Disk Scheduling
 * At each step, picks the unserviced request closest to current head position. */

#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, head, req[100], order[100], done[100] = {0}, seek = 0;

    printf("Enter number of requests: ");
    if (scanf("%d", &n) != 1 || n <= 0 || n > 100) return 1;

    printf("Enter %d requests (0-199): ", n);
    for (int i = 0; i < n; i++) scanf("%d", &req[i]);

    printf("Enter initial head: ");
    scanf("%d", &head);

    for (int step = 0; step < n; step++) {
        int best = -1, min = 9999;
        for (int i = 0; i < n; i++) {
            int d = abs(req[i] - head);
            if (!done[i] && d < min) { min = d; best = i; }
        }
        done[best] = 1;
        order[step] = req[best];
        seek += min;
        head = req[best];
    }

    printf("Service Order: ");
    for (int i = 0; i < n; i++) printf("%d%s", order[i], i < n - 1 ? " -> " : "\n");
    printf("Total Seek Distance: %d\n", seek);
    return 0;
}
