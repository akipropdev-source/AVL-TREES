# AVL Tree Insertion in Python

A short implementation of a self-balancing AVL tree. After each insertion, the code checks whether any node has become imbalanced and fixes it with rotations, keeping the tree height at O(log n).

## How It Works

1. Insert the key as in a normal binary search tree (duplicates are ignored).
2. Update the height of each node on the way back up.
3. Compute the balance factor: `height(left) - height(right)`.
4. If it falls outside -1 to 1, rebalance:

| Case | Condition | Fix |
|------|-----------|-----|
| Left-Left | balance > 1, key < left.key | Right rotation |
| Right-Right | balance < -1, key > right.key | Left rotation |
| Left-Right | balance > 1, key > left.key | Left rotate child, then right rotate |
| Right-Left | balance < -1, key < right.key | Right rotate child, then left rotate |

## Functions

- `insertToAVL(node, key)`: inserts a key and rebalances.
- `rightRotate(y)` / `leftRotate(x)`: the two rotations.
- `height(node)` / `getBalance(node)`: height and balance factor helpers.
- `preOrder(root)`: prints the tree in preorder.

## Run

```bash
python avl_tree.py
```

Inserting `10, 20, 30, 40, 50, 25` prints:

```
30 20 10 25 40 50
```

## Complexity

- Insertion: O(log n) time
- Space: O(log n) for the recursion stack

Requires Python 3 and no external libraries.
