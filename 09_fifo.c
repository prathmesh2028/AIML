/* Practical 9: FIFO Page Replacement
 * Frames start empty (-1). Oldest loaded page is replaced via circular index. */

#include <stdio.h>

int main(void) {
    int f, n, pages[100], frames[20], front = 0, faults = 0;

    printf("Enter frames and pages count: ");
    if (scanf("%d %d", &f, &n) != 2 || f <= 0 || f > 20 || n <= 0 || n > 100) return 1;

    printf("Enter %d page references: ", n);
    for (int i = 0; i < n; i++) scanf("%d", &pages[i]);
    for (int i = 0; i < f; i++) frames[i] = -1;

    for (int i = 0; i < n; i++) {
        int hit = 0;
        for (int j = 0; j < f; j++)
            if (frames[j] == pages[i]) { hit = 1; break; }

        if (!hit) { // Replace oldest page at `front`
            frames[front] = pages[i];
            front = (front + 1) % f;
            faults++;
        }

        printf("Ref %2d -> [ ", pages[i]);
        for (int j = 0; j < f; j++)
            frames[j] == -1 ? printf("- ") : printf("%d ", frames[j]);
        printf("] %s\n", hit ? "(Hit)" : "(Fault)");
    }

    printf("Total Page Faults: %d\n", faults);
    return 0;
}
