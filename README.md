# OS Practical Examination Programs

Complete set of 12 standalone Operating Systems practical programs (Shell Scripting, Process Management, POSIX Thread Synchronization, Deadlock Avoidance, Page Replacement, and Disk Scheduling), written for Linux/Ubuntu lab environments.

---

## Quick File Index

| # | Topic | File | Type |
|---|-------|------|------|
| 1 | Address Book (Create, Insert, Delete, Exit) | [`01_address_book_insert_delete.sh`](01_address_book_insert_delete.sh) | Bash Script |
| 2 | Zombie Process State Demonstration | [`02_zombie_process.c`](02_zombie_process.c) | C (`fork`, `ps`) |
| 3 | Address Book (Create, View Table, Modify, Exit) | [`03_address_book_view_modify.sh`](03_address_book_view_modify.sh) | Bash Script |
| 4 | Orphan Process State Demonstration | [`04_orphan_process.c`](04_orphan_process.c) | C (`fork`, `getppid`) |
| 5 | Producer-Consumer (10 items, buffer size 5) | [`05_producer_consumer_10.c`](05_producer_consumer_10.c) | C (`pthread`, `sem_t`) |
| 6 | Dining Philosophers Deadlock Avoidance | [`06_dining_philosophers.c`](06_dining_philosophers.c) | C (`pthread`, `sem_t`) |
| 7 | Banker's Algorithm (Safety Check) | [`07_bankers_algorithm.c`](07_bankers_algorithm.c) | C |
| 8 | Producer-Consumer (5 items, buffer size 5) | [`08_producer_consumer_5.c`](08_producer_consumer_5.c) | C (`pthread`, `sem_t`) |
| 9 | FIFO Page Replacement | [`09_fifo_page_replacement.c`](09_fifo_page_replacement.c) | C |
| 10 | SSTF Disk Scheduling | [`10_sstf_disk_scheduling.c`](10_sstf_disk_scheduling.c) | C |
| 11 | Address Book (Create, Insert, Delete, Exit) | [`11_address_book_insert_delete.sh`](11_address_book_insert_delete.sh) | Bash Script |
| 12 | Producer-Consumer (7 items, buffer size 5) | [`12_producer_consumer_7.c`](12_producer_consumer_7.c) | C (`pthread`, `sem_t`) |

---

## Difficulty Ranking & Exam Study Order (Easiest → Hardest)

Use this order when revising for your practical exam—lock in the quick wins first, then practice concurrency and synchronization:

| Rank | Difficulty | Practical # | File | Why this level? |
|---|---|---|---|---|
| 1 | Easy | 9 | [`09_fifo_page_replacement.c`](09_fifo_page_replacement.c) | Simple 1D array + circular `front` index; zero OS/thread quirks. |
| 2 | Easy | 10 | [`10_sstf_disk_scheduling.c`](10_sstf_disk_scheduling.c) | Straightforward greedy minimum-distance loop with a `visited[]` array. |
| 3 | Easy–Medium | 1 | [`01_address_book_insert_delete.sh`](01_address_book_insert_delete.sh) | Basic Bash menu + file I/O; main catch is exact ID matching (`awk`) to reject duplicates. |
| 4 | Easy–Medium | 11 | [`11_address_book_insert_delete.sh`](11_address_book_insert_delete.sh) | Same structure and complexity as Practical 1. |
| 5 | Medium | 3 | [`03_address_book_view_modify.sh`](03_address_book_view_modify.sh) | Adds `printf` table formatting (`IFS='|'`) and updating matching records with `awk`. |
| 6 | Medium | 4 | [`04_orphan_process.c`](04_orphan_process.c) | Introduces `fork()`, `getppid()`, and parent/child sleep timing to show adoption. |
| 7 | Medium | 2 | [`02_zombie_process.c`](02_zombie_process.c) | Uses `fork()`, skipping `wait()`, and verifying the `Z` (`<defunct>`) state via `ps`. |
| 8 | Medium–Hard | 7 | [`07_bankers_algorithm.c`](07_bankers_algorithm.c) | 2D matrices (`Allocation`, `Max`, `Need`), `Work`/`Finish` loops, and strict `SAFE`/`NOT SAFE` output. |
| 9 | Hard | 8 | [`08_producer_consumer_5.c`](08_producer_consumer_5.c) | POSIX threads + 2 counting semaphores (`empty`, `full`) + `mutex` lock ordering (5 items). |
| 10 | Hard | 12 | [`12_producer_consumer_7.c`](12_producer_consumer_7.c) | Same synchronization pattern as Practical 8, wraps buffer size 5 across 7 items. |
| 11 | Hard | 5 | [`05_producer_consumer_10.c`](05_producer_consumer_10.c) | Same synchronization pattern wrapping buffer size 5 twice across 10 items. |
| 12 | Hardest | 6 | [`06_dining_philosophers.c`](06_dining_philosophers.c) | 5 threads, 5 binary fork semaphores + `room` counting semaphore (`4`) to prevent circular wait deadlock. |

---

## How to Compile & Run (Linux / Ubuntu / WSL)

> **Note for Windows users:** Programs 2, 4, 5, 6, 8, and 12 use Linux POSIX APIs (`fork()`, `ps`, `<pthread.h>`, `<semaphore.h>`). Run them on a Linux terminal, Ubuntu VM, or WSL (`wsl --install -d Ubuntu`).

### 1. Shell Scripts (Practicals 1, 3, 11)

Make executable and run with `bash`:

```bash
chmod +x 01_address_book_insert_delete.sh 03_address_book_view_modify.sh 11_address_book_insert_delete.sh

./01_address_book_insert_delete.sh
./03_address_book_view_modify.sh
./11_address_book_insert_delete.sh
```

*Note:* All three scripts store records in `addressbook.txt` using `|` as a delimiter (`ID|Name|Phone|Address`) and use exact field matching via `awk` so duplicate IDs are rejected reliably even if names contain spaces.

---

### 2. Process Control Programs (Practicals 2, 4)

#### Practical 2 — Zombie State
```bash
gcc -Wall -Wextra 02_zombie_process.c -o 02_zombie_process
./02_zombie_process
```
- **Sample Input:** `5` followed by `40 10 50 20 30`
- **What to observe:** The child sorts and exits immediately while the parent sleeps without `wait()`. The program runs `ps -p <child_pid> -o pid,ppid,stat,comm`, showing status **`Z`** / **`Z+`** (`<defunct>`).

#### Practical 4 — Orphan State
```bash
gcc -Wall -Wextra 04_orphan_process.c -o 04_orphan_process
./04_orphan_process
```
- **Sample Input:** `5` followed by `9 3 7 1 5`
- **What to observe:** The child prints its initial `PPID` (the parent's PID), then sleeps while the parent exits without `wait()`. After waking up, the child's `PPID` changes to `1` (`init`) or the `systemd --user` subreaper PID, proving adoption.

---

### 3. POSIX Thread & Semaphore Programs (Practicals 5, 6, 8, 12)

> **Important:** Always link with **`-lpthread`** when compiling POSIX thread programs.

```bash
# Practical 5: Producer-Consumer (10 items)
gcc -Wall -Wextra 05_producer_consumer_10.c -lpthread -o 05_producer_consumer_10
./05_producer_consumer_10

# Practical 6: Dining Philosophers (5 philosophers, room = 4, 3 rounds)
gcc -Wall -Wextra 06_dining_philosophers.c -lpthread -o 06_dining_philosophers
./06_dining_philosophers

# Practical 8: Producer-Consumer (5 items)
gcc -Wall -Wextra 08_producer_consumer_5.c -lpthread -o 08_producer_consumer_5
./08_producer_consumer_5

# Practical 12: Producer-Consumer (7 items)
gcc -Wall -Wextra 12_producer_consumer_7.c -lpthread -o 12_producer_consumer_7
./12_producer_consumer_7
```

---

### 4. Algorithm Programs (Practicals 7, 9, 10)

These use standard C (`stdio.h`, `stdlib.h`, `stdbool.h`) and compile on both Linux and Windows (MinGW `gcc`):

#### Practical 7 — Banker's Algorithm
```bash
gcc -Wall -Wextra 07_bankers_algorithm.c -o 07_bankers_algorithm
./07_bankers_algorithm
```
- **Sample Safe Input:**
  - Processes: `5`, Resource types: `3`
  - Allocation:
    ```text
    0 1 0
    2 0 0
    3 0 2
    2 1 1
    0 0 2
    ```
  - Maximum:
    ```text
    7 5 3
    3 2 2
    9 0 2
    2 2 2
    4 3 3
    ```
  - Available: `3 3 2`
- **Output:** `SAFE`

#### Practical 9 — FIFO Page Replacement
```bash
gcc -Wall -Wextra 09_fifo_page_replacement.c -o 09_fifo_page_replacement
./09_fifo_page_replacement
```
- **Sample Input:** Frames `3`, Pages `12`, String `7 0 1 2 0 3 0 4 2 3 0 3`
- **Output:** Prints frame contents after every reference and `Total Page Faults: 10`.

#### Practical 10 — SSTF Disk Scheduling
```bash
gcc -Wall -Wextra 10_sstf_disk_scheduling.c -o 10_sstf_disk_scheduling
./10_sstf_disk_scheduling
```
- **Sample Input:** Requests `8`, Queue `98 183 37 122 14 124 65 67`, Initial Head `53`
- **Output:** `Order in which requests are serviced: 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183` (Total Seek Distance: `236 cylinders`).

---

## Quick Viva Cheat Sheet

- **Zombie vs Orphan:**
  - **Zombie:** Child exits first; parent hasn't called `wait()` yet (`STAT = Z`, `<defunct>`). Still holds a PID entry in the process table.
  - **Orphan:** Parent exits first; child is still running and gets adopted by `init` (`PID 1`) / `systemd`.
- **Producer-Consumer Semaphores:**
  - `empty` = `BUFFER_SIZE` (blocks producer when buffer is full).
  - `full` = `0` (blocks consumer when buffer is empty).
  - `mutex` = binary lock preventing race conditions on `buffer`, `in`, and `out`.
- **Dining Philosophers Deadlock Avoidance:**
  - Initializing `room` semaphore to `4` (for `5` philosophers) breaks the **Circular Wait** Coffman condition because at least one philosopher in the room can always acquire both forks.
- **Banker's Algorithm:**
  - `Need[i][j] = Max[i][j] - Allocation[i][j]`. A state is `SAFE` only if all processes can finish in some sequence with `Need[i] <= Work` at each step.
