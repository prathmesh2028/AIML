# OS Practical Exam Guide (All 12 Programs)

Short, exam-ready implementations of all 12 OS practical programs for Linux/Ubuntu.

---

## Difficulty Ranking (Easiest → Hardest)

| Rank | Level | # | File | Topic & Compile / Run Command |
|---|---|---|---|---|
| 1 | Easy | 9 | [`09_fifo.c`](09_fifo.c) | FIFO Page Replacement — `gcc 09_fifo.c && ./a.out` |
| 2 | Easy | 10 | [`10_sstf.c`](10_sstf.c) | SSTF Disk Scheduling — `gcc 10_sstf.c && ./a.out` |
| 3 | Easy–Med | 1 | [`01_addr.sh`](01_addr.sh) | Address Book (Insert/Delete) — `bash 01_addr.sh` |
| 4 | Easy–Med | 11 | [`11_addr.sh`](11_addr.sh) | Address Book (Insert/Delete) — `bash 11_addr.sh` |
| 5 | Medium | 3 | [`03_addr_view.sh`](03_addr_view.sh) | Address Book (Table View/Modify) — `bash 03_addr_view.sh` |
| 6 | Medium | 4 | [`04_orphan.c`](04_orphan.c) | Orphan Process (`fork`, `getppid`) — `gcc 04_orphan.c && ./a.out` |
| 7 | Medium | 2 | [`02_zombie.c`](02_zombie.c) | Zombie Process (`fork`, `ps`) — `gcc 02_zombie.c && ./a.out` |
| 8 | Med–Hard | 7 | [`07_banker.c`](07_banker.c) | Banker's Safety Check — `gcc 07_banker.c && ./a.out` |
| 9 | Hard | 8 | [`08_pc5.c`](08_pc5.c) | Producer-Consumer (5 items) — `gcc 08_pc5.c -lpthread && ./a.out` |
| 10 | Hard | 12 | [`12_pc7.c`](12_pc7.c) | Producer-Consumer (7 items) — `gcc 12_pc7.c -lpthread && ./a.out` |
| 11 | Hard | 5 | [`05_pc10.c`](05_pc10.c) | Producer-Consumer (10 items) — `gcc 05_pc10.c -lpthread && ./a.out` |
| 12 | Hardest | 6 | [`06_dining.c`](06_dining.c) | Dining Philosophers — `gcc 06_dining.c -lpthread && ./a.out` |

---

## Quick Run Cheat Sheet (By Program #)

| # | Command | Sample Input / What to Check |
|---|---|---|
| **1** | `bash 01_addr.sh` | Menu `a/b/c/d`; rejects duplicate IDs; deletes by ID |
| **2** | `gcc 02_zombie.c && ./a.out` | Input: `5` then `40 10 50 20 30` → `ps` shows `Z` (`<defunct>`) |
| **3** | `bash 03_addr_view.sh` | Menu `a/b/e/f`; displays table (`b`) and modifies by ID (`e`) |
| **4** | `gcc 04_orphan.c && ./a.out` | Input: `5` then `9 3 7 1 5` → `PPID` changes to `1` / `systemd` |
| **5** | `gcc 05_pc10.c -lpthread && ./a.out` | Produces & consumes 10 items (buffer size 5) |
| **6** | `gcc 06_dining.c -lpthread && ./a.out` | 5 philosophers eat 3 rounds each with `room = 4` (no deadlock) |
| **7** | `gcc 07_banker.c && ./a.out` | Prints only `SAFE` or `NOT SAFE` (see sample input below) |
| **8** | `gcc 08_pc5.c -lpthread && ./a.out` | Produces & consumes 5 items (buffer size 5) |
| **9** | `gcc 09_fifo.c && ./a.out` | Input: `3 12` then `7 0 1 2 0 3 0 4 2 3 0 3` → `10` faults |
| **10** | `gcc 10_sstf.c && ./a.out` | Input: `8`, `98 183 37 122 14 124 65 67`, `53` → `65->67->37->14->98->122->124->183` |
| **11** | `bash 11_addr.sh` | Menu `a/b/c/d`; rejects duplicate IDs; deletes by ID |
| **12** | `gcc 12_pc7.c -lpthread && ./a.out` | Produces & consumes 7 items (buffer size 5) |

> **Windows Note:** Programs **2, 4, 5, 6, 8, 12** use Linux POSIX APIs (`fork()`, `ps`, `<pthread.h>`, `<semaphore.h>`) and must be run on Linux/Ubuntu or WSL.

---

## Sample Input for Banker's Algorithm (`07_banker.c`)

```text
5 3
0 1 0
2 0 0
3 0 2
2 1 1
0 0 2
7 5 3
3 2 2
9 0 2
2 2 2
4 3 3
3 3 2
```
Output: `SAFE`

---

## Quick Viva Notes

- **Zombie vs Orphan:**
  - **Zombie:** Child exits first; parent doesn't call `wait()` (`STAT = Z`, `<defunct>`).
  - **Orphan:** Parent exits first; kernel adopts child under `init` (`PID 1`) / `systemd`.
- **Producer-Consumer Semaphores:** `empty = 5` (free slots), `full = 0` (filled slots), `mutex` protects buffer indices `in` and `out`. Always call `sem_wait` **before** `pthread_mutex_lock`.
- **Dining Philosophers:** `room = 4` for 5 philosophers breaks **Circular Wait**, guaranteeing deadlock freedom.
- **Banker's Algorithm:** `Need = Max - Allocation`; a state is `SAFE` if all processes can finish with `Need[i] <= Work`.
