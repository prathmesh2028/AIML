/*
 * Practical 6: Deadlock Avoidance by Dining Philosophers
 *
 * Explanation:
 *   5 philosophers share 5 forks (each fork is a binary semaphore initialized to 1).
 *   To avoid circular wait deadlock (all 5 picking up their left fork simultaneously),
 *   a counting semaphore `room` initialized to 4 limits the number of philosophers
 *   allowed to attempt picking up forks concurrently.
 */

#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <unistd.h>

#define NUM_PHILOSOPHERS 5
#define ROUNDS 3

sem_t forks[NUM_PHILOSOPHERS];
sem_t room;

void *philosopher(void *arg) {
    int id = *(int *)arg;
    int left = id;
    int right = (id + 1) % NUM_PHILOSOPHERS;

    for (int round = 1; round <= ROUNDS; round++) {
        printf("Philosopher %d is thinking (round %d)\n", id, round);
        sleep(1);

        sem_wait(&room);           /* At most 4 philosophers can enter */
        sem_wait(&forks[left]);    /* Pick up left fork */
        sem_wait(&forks[right]);   /* Pick up right fork */

        printf("Philosopher %d is eating (round %d) using forks %d and %d\n",
               id, round, left, right);
        sleep(1);

        sem_post(&forks[right]);   /* Put down right fork */
        sem_post(&forks[left]);    /* Put down left fork */
        sem_post(&room);           /* Leave room */
    }

    printf("Philosopher %d finished all %d rounds.\n", id, ROUNDS);
    return NULL;
}

int main(void) {
    pthread_t threads[NUM_PHILOSOPHERS];
    int ids[NUM_PHILOSOPHERS];

    sem_init(&room, 0, NUM_PHILOSOPHERS - 1);
    for (int i = 0; i < NUM_PHILOSOPHERS; i++) {
        sem_init(&forks[i], 0, 1);
        ids[i] = i;
    }

    for (int i = 0; i < NUM_PHILOSOPHERS; i++) {
        pthread_create(&threads[i], NULL, philosopher, &ids[i]);
    }

    for (int i = 0; i < NUM_PHILOSOPHERS; i++) {
        pthread_join(threads[i], NULL);
    }

    for (int i = 0; i < NUM_PHILOSOPHERS; i++) {
        sem_destroy(&forks[i]);
    }
    sem_destroy(&room);

    return 0;
}
