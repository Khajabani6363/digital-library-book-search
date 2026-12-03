[README.md](https://github.com/user-attachments/files/35820809/README.md)
# Digital Library Book Search System

## What the project does
Searches books by ISBN and title, and compares collision handling methods.

## Syllabus topics used
Hash functions, chaining, open addressing, linear and binary search (M5)

## How to run
```bash
python library_search.py
```

## How it works

### 1. Hash function
The digits of the ISBN are added and divided by the table size (7). The remainder is the index. Example: ISBN 1029 gives 1+0+2+9 = 12, and 12 % 7 = 5.

### 2. Chaining
Each index holds a list. Books with the same index are added to the same list. ISBN 1022 and 1029 both map to index 5.

```text
--- CHAINING HASH TABLE ---
Index 0: 1015 (Digital Electronics)
Index 1: Empty
Index 2: 1001 (Python Programming) -> 1008 (Data Structures)
Index 3: 1036 (Operating Systems)
Index 4: Empty
Index 5: 1022 (Computer Networks) -> 1029 (Database Management)
Index 6: Empty
```

### 3. Open addressing (linear probing)
Each index holds one book. If it is occupied, the next index is tried, wrapping to 0 at the end. ISBN 1029 finds index 5 occupied and moves to index 6.

```text
--- OPEN ADDRESSING HASH TABLE ---
Index 0: 1015 - Digital Electronics
Index 1: Empty
Index 2: 1001 - Python Programming
Index 3: 1008 - Data Structures
Index 4: 1036 - Operating Systems
Index 5: 1022 - Computer Networks
Index 6: 1029 - Database Management
```

### 4. Search by ISBN
The ISBN is hashed to find the starting index. Chaining checks the list at that index; open addressing probes forward until it finds the book or an empty slot.

```text
Enter ISBN: 1029
Searching using Chaining:

Book Found!
ISBN   : 1029
Title  : Database Management
Author : Raghu Ramakrishnan

Searching using Open Addressing:

Book Found!
ISBN   : 1029
Title  : Database Management
Author : Raghu Ramakrishnan
```

### 5. Linear search by title
Titles are compared one by one from the first book until a match is found. Upper and lower case are ignored.

```text
Enter book title: Computer Networks
Linear Search Result:

Book Found!
ISBN   : 1022
Title  : Computer Networks
Author : Andrew Tanenbaum
```

### 6. Binary search by title
Books are first sorted by title. The middle title is compared, and half of the remaining list is discarded each time until a match is found.

```text
Enter book title: Operating Systems
Binary Search Result:

Book Found!
ISBN   : 1036
Title  : Operating Systems
Author : Galvin
```

### 7. Collision comparison
Chaining counts one collision when a book enters a non-empty list. Open addressing counts every occupied slot it checks, so its count here is higher.

```text
===== COLLISION COMPARISON =====
Chaining collisions       : 2
Open Addressing collisions: 3
```
