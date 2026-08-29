# LeetCode 84 – Largest Rectangle in Histogram

## Problem

Given an array of integers `heights` representing the heights of bars in a histogram, where each bar has a width of `1`, find the area of the largest rectangle that can be formed in the histogram.

## Example

### Input

```text
heights = [2,1,5,6,2,3]
```

### Output

```text
10
```

The largest rectangle has height `5` and width `2`, so its area is `5 × 2 = 10`.

## Approach

I used a **Monotonic Stack**.

The stack stores indices of bars in increasing order of height.

When a smaller bar is found, I remove taller bars from the stack and calculate the maximum rectangle area possible for each removed bar.

A `0` is added at the end to make sure all remaining bars are processed.

## Complexity

* **Time Complexity:** `O(N)`
* **Space Complexity:** `O(N)`

## Language

**Python**

## LeetCode

**Problem:** 84. Largest Rectangle in Histogram
**Difficulty:** Hard
**Topic:** Array, Stack, Monotonic Stack

## Author

T.Nandhini
