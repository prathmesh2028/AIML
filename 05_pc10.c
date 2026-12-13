/* Practical 5: Producer-Consumer (10 items, bounded buffer size 5)
 * empty tracks free slots (5), full tracks filled slots (0), mutex guards buffer. */

#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>

#define SIZE 5
#define ITEMS 10

int buf[SIZE], in = 0, out = 0;
sem_t empty, full;
pthread_mutex_t mutex;

void *producer(void *arg) {
    (void)arg;
    for (int i = 1; i <= ITEMS; i++) {
        sem_wait(&empty);             // Block if buffer is full
        pthread_mutex_lock(&mutex);   // Lock critical section
        buf[in] = i * 10;
        printf("Produced %d at [%d]\n", buf[in], in);
        in = (in + 1) % SIZE;
        pthread_mutex_unlock(&mutex);
        sem_post(&full);              // Signal filled slot
    }
    return NULL;
}

void *consumer(void *arg) {
    (void)arg;
    for (int i = 1; i <= ITEMS; i++) {
        sem_wait(&full);              // Block if buffer is empty
        pthread_mutex_lock(&mutex);   // Lock critical section
        printf("Consumed %d from [%d]\n", buf[out], out);
        out = (out + 1) % SIZE;
        pthread_mutex_unlock(&mutex);
        sem_post(&empty);             // Signal free slot
    }
    return NULL;
}

int main(void) {
    pthread_t p, c;
    sem_init(&empty, 0, SIZE);
    sem_init(&full, 0, 0);
    pthread_mutex_init(&mutex, NULL);

    pthread_create(&p, NULL, producer, NULL);
    pthread_create(&c, NULL, consumer, NULL);
    pthread_join(p, NULL);
    pthread_join(c, NULL);

    sem_destroy(&empty);
    sem_destroy(&full);
    pthread_mutex_destroy(&mutex);
    return 0;
}
