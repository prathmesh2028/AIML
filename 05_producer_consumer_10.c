/*
 * Practical 5: Producer-Consumer Problem (10 items, buffer size 5)
 *
 * Explanation:
 *   Uses POSIX threads and two counting semaphores:
 *     - empty (initialized to BUFFER_SIZE = 5): tracks free slots
 *     - full  (initialized to 0): tracks occupied slots
 *   A mutex protects critical section access to the circular buffer.
 */

#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>

#define BUFFER_SIZE 5
#define TOTAL_ITEMS 10

int buffer[BUFFER_SIZE];
int in = 0;
int out = 0;

sem_t empty;
sem_t full;
pthread_mutex_t mutex;

void *producer(void *arg) {
    (void)arg;
    for (int i = 1; i <= TOTAL_ITEMS; i++) {
        sem_wait(&empty);              /* Wait if buffer is full */
        pthread_mutex_lock(&mutex);    /* Enter critical section */

        buffer[in] = i * 10;
        printf("Producer produced item %d at buffer[%d]\n", buffer[in], in);
        in = (in + 1) % BUFFER_SIZE;

        pthread_mutex_unlock(&mutex);  /* Leave critical section */
        sem_post(&full);               /* Increment filled slot count */
    }
    return NULL;
}

void *consumer(void *arg) {
    (void)arg;
    for (int i = 1; i <= TOTAL_ITEMS; i++) {
        sem_wait(&full);               /* Wait if buffer is empty */
        pthread_mutex_lock(&mutex);    /* Enter critical section */

        int item = buffer[out];
        printf("Consumer consumed item %d from buffer[%d]\n", item, out);
        out = (out + 1) % BUFFER_SIZE;

        pthread_mutex_unlock(&mutex);  /* Leave critical section */
        sem_post(&empty);              /* Increment free slot count */
    }
    return NULL;
}

int main(void) {
    pthread_t prod_tid, cons_tid;

    sem_init(&empty, 0, BUFFER_SIZE);
    sem_init(&full, 0, 0);
    pthread_mutex_init(&mutex, NULL);

    pthread_create(&prod_tid, NULL, producer, NULL);
    pthread_create(&cons_tid, NULL, consumer, NULL);

    pthread_join(prod_tid, NULL);
    pthread_join(cons_tid, NULL);

    sem_destroy(&empty);
    sem_destroy(&full);
    pthread_mutex_destroy(&mutex);

    return 0;
}
