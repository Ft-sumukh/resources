# DSA Lesson 1: Arrays, Hashing & Prefix Sums

**Status:** Active

## Key Patterns to Master
- **Frequency / Complement Hashing:** Trade space for $O(1)$ average lookup (`std::unordered_map` / `dict`). Watch for hash collisions in C++ (`unordered_map` worst-case $O(N)$) and custom hash functions.
- **Prefix Sum + Hash Map:** Transform subarray sum query `sum(i..j) == k` into `prefix[j] - prefix[i-1] == k` $\implies$ check if `prefix[j] - k` exists in the map of seen prefix sums (counts or earliest index).
- **In-Place Array Indexing / Cyclic Marking:** Use array indices `[0..n-1]` or sign-flipping for $O(1)$ auxiliary space.

## Practice Problem Archetypes
1. **Medium:** *Subarray Sum Equals K* (with negative numbers) or *Product of Array Except Self* (prefix/suffix products without division).
2. **Hard / Variant:** *Subarray Sums Divisible by K* (negative modulo handling: `((sum % k) + k) % k` in C++) or *First Missing Positive* ($O(1)$ space cyclic placement).

## Optimal Targets
- Prefix-map variants: $O(N)$ time, $O(N)$ space.
- Prefix/suffix product or cyclic placement variants: $O(N)$ time, $O(1)$ auxiliary space (excluding output).

## Mastery Check
- Why can `std::unordered_map` in C++ degrade to $O(N)$ per lookup on adversarial inputs, and how does `prefix_sum % k` behave when `prefix_sum` is negative in C++ vs. Python?

## Your Notes & Solutions
*(Pending completion)*
