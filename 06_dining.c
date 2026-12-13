/* Practical 6: Dining Philosophers (Deadlock Avoidance)
 * 5 philosophers, 5 binary fork semaphores, and `room` semaphore initialized to 4
 * so at most 4 philosophers try to pick up forks simultaneously (no deadlock). */

#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <unistd.h>

#define N 5
#define ROUNDS 3

sem_t forks[N], room;

void *philosopher(void *arg) {
    int id = *(int *)arg;
    int left = id, right = (id + 1) % N;

    for (int r = 1; r <= ROUNDS; r++) {
        printf("Philosopher %d thinking (round %d)\n", id, r);
        sleep(1);

        sem_wait(&room);         // Allow at most 4 philosophers in room
        sem_wait(&forks[left]);  // Pick up left fork
        sem_wait(&forks[right]); // Pick up right fork

        printf("Philosopher %d eating (round %d)\n", id, r);
        sleep(1);

        sem_post(&forks[right]);
        sem_post(&forks[left]);
        sem_post(&room);
    }
    return NULL;
}

int main(void) {
    pthread_t t[N];
    int id[N];

    sem_init(&room, 0, N - 1);
    for (int i = 0; i < N; i++) {
        sem_init(&forks[i], 0, 1);
        id[i] = i;
    }
    for (int i = 0; i < N; i++) pthread_create(&t[i], NULL, philosopher, &id[i]);
    for (int i = 0; i < N; i++) pthread_join(t[i], NULL);

    for (int i = 0; i < N; i++) sem_destroy(&forks[i]);
    sem_destroy(&room);
    return 0;
}
