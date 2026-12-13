/*
 * Practical 9: FIFO Page Replacement Algorithm
 *
 * Explanation:
 *   All frames start empty (-1). When a referenced page is not in any frame
 *   (page fault), it replaces the oldest page using a circular FIFO index
 *   `front = (front + 1) % num_frames`.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

int main(void) {
    int num_frames, num_pages;

    printf("Enter number of frames: ");
    if (scanf("%d", &num_frames) != 1 || num_frames <= 0) {
        fprintf(stderr, "Invalid number of frames.\n");
        return 1;
    }

    printf("Enter number of pages: ");
    if (scanf("%d", &num_pages) != 1 || num_pages <= 0) {
        fprintf(stderr, "Invalid number of pages.\n");
        return 1;
    }

    int *pages = malloc((size_t)num_pages * sizeof(int));
    int *frames = malloc((size_t)num_frames * sizeof(int));
    if (!pages || !frames) {
        perror("malloc");
        free(pages);
        free(frames);
        return 1;
    }

    printf("Enter page reference string (%d integers): ", num_pages);
    for (int i = 0; i < num_pages; i++) {
        scanf("%d", &pages[i]);
    }

    for (int i = 0; i < num_frames; i++) {
        frames[i] = -1;
    }

    int front = 0;
    int page_faults = 0;

    printf("\nPage Reference -> Frame Contents\n");
    for (int i = 0; i < num_pages; i++) {
        int current = pages[i];
        bool hit = false;

        for (int j = 0; j < num_frames; j++) {
            if (frames[j] == current) {
                hit = true;
                break;
            }
        }

        if (!hit) {
            frames[front] = current;
            front = (front + 1) % num_frames;
            page_faults++;
        }

        printf("Page %2d -> [ ", current);
        for (int j = 0; j < num_frames; j++) {
            if (frames[j] == -1) {
                printf("- ");
            } else {
                printf("%d ", frames[j]);
            }
        }
        printf("] (%s)\n", hit ? "Hit" : "Page Fault");
    }

    printf("\nTotal Page Faults: %d\n", page_faults);

    free(pages);
    free(frames);
    return 0;
}
