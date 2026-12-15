# DSA Lesson 1: Arrays, Hashing & Prefix Sums

**Status:** Active | **Target Complexity:** $O(N)$ Time, $O(1)$–$O(N)$ Space

---

## 1. Core Patterns & Invariants

### A. Complement & Frequency Hashing
Use a hash map (`std::unordered_map` in C++, `dict` / `collections.Counter` in Python) to eliminate inner linear scans ($O(N^2) \to O(N)$).
- **Watch out in C++:** `std::unordered_map` uses deterministic identity hashing for integers, which can be attacked on platforms like Codeforces to cause $O(N)$ bucket collisions ($O(N^2)$ total). Use a splitmix64 custom hash or `std::map` when adversarial inputs are possible.
- **Key rule:** Update the hash map *after* querying if you need distinct indices (`i < j`).

### B. Prefix Sum + Hash Map
A subarray `nums[i..j]` has sum:

$$\text{sum}(i..j) = P[j] - P[i - 1]$$

To test whether $\text{sum}(i..j) = k$, rearrange to:

$$P[i - 1] = P[j] - k$$

- **Seed the map:** Initialize `seen[0] = 1` (for counting subarrays) or `first_idx[0] = -1` (for longest subarray) so subarrays starting at index `0` are captured cleanly.
- **Why sliding window fails here:** When negative numbers exist, prefix sums are not monotonic, so shrinking a two-pointer window loses valid solutions. Prefix sum + hash map handles arbitrary negative values in $O(N)$.

### C. Negative Modulo Normalization (Divisibility Variants)
For `sum(i..j) % k == 0`, we need `P[j] % k == P[i-1] % k`.
- **Python:** `-1 % 5 == 4` (always in `[0, k-1]`).
- **C++:** `-1 % 5 == -1` (truncated toward zero). Always normalize:
  ```cpp
  int rem = ((prefix_sum % k) + k) % k;
  ```

### D. In-Place Cyclic Placement ($O(1)$ Space)
When values lie in `[1..n]` (or `[0..n-1]`), treat the array itself as a hash table by swapping `nums[i]` to its target index `nums[i] - 1` while `1 <= nums[i] <= n` and `nums[nums[i] - 1] != nums[i]`.

---

## 2. Reference Templates

### Prefix Sum + Hash Map (Count Subarrays Summing to `k`)

```cpp
int subarraySum(const vector<int>& nums, int k) {
    unordered_map<long long, int> count;
    count[0] = 1;
    long long prefix = 0;
    int ans = 0;
    for (int x : nums) {
        prefix += x;
        auto it = count.find(prefix - k);
        if (it != count.end()) ans += it->second;
        count[prefix]++;
    }
    return ans;
}
```

```python
from collections import defaultdict

def subarray_sum(nums: list[int], k: int) -> int:
    count = defaultdict(int)
    count[0] = 1
    prefix = 0
    ans = 0
    for x in nums:
        prefix += x
        ans += count[prefix - k]
        count[prefix] += 1
    return ans
```

---

## 3. Practice Problem Archetypes

| Level | Archetype | Core Idea | Target Complexity |
| :--- | :--- | :--- | :--- |
| **Medium** | **Subarray Sum Equals K** *(or Product of Array Except Self)* | Track running prefix frequency map (`count[0] = 1`); for Product Except Self, compute prefix pass left-to-right and suffix multiplier right-to-left directly into output. | $O(N)$ time, $O(N)$ space (or $O(1)$ extra for Product) |
| **Hard / Variant** | **Subarray Sums Divisible by K** *(or First Missing Positive)* | Normalize remainder `((sum % k) + k) % k` and accumulate pair counts; for First Missing Positive, place `x` at index `x - 1` via cyclic swap then scan for first `nums[i] != i + 1`. | $O(N)$ time, $O(\min(N, K))$ or $O(1)$ space |

---

## 4. Mastery Check (Required to Unlock Lesson 2)

1. In C++, why can `std::unordered_map` degrade to $O(N)$ per lookup on adversarial inputs, and what happens with `prefix_sum % k` when `prefix_sum` is negative in C++ vs. Python?

---

## 5. Notes & Solutions
*(Add your C++ / Python solutions and Mastery Check answer here when ready.)*
