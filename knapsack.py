# 0/1 Knapsack Problem using Dynamic Programming

## Aim

To find the maximum value that can be obtained by selecting items with given weights and values without exceeding the capacity of the knapsack using Dynamic Programming.

---

## Objective

- To understand the working of the 0/1 Knapsack problem.
- To implement the Knapsack problem using Dynamic Programming.
- To maximize the total value within the given capacity.
- To analyze the time and space complexity of the algorithm.

---

## Introduction

The **0/1 Knapsack Problem** is a classic optimization problem. Given a set of items, where each item has a weight and a value, the objective is to select items such that the total weight does not exceed the capacity of the knapsack while maximizing the total value.

In the 0/1 Knapsack problem, each item can either be **selected (1)** or **not selected (0)**. An item cannot be selected more than once.

Dynamic Programming is used to solve the problem by breaking it into smaller subproblems and storing their results to avoid repeated calculations.

---

## Algorithm

1. Start.
2. Read the number of items.
3. Read the weight and value of each item.
4. Read the maximum capacity of the knapsack.
5. Create a DP table to store the maximum value for each capacity.
6. For each item, check whether its weight is less than or equal to the current capacity.
7. If the item can be included, calculate the value by including and excluding the item.
8. Store the maximum of these two values in the DP table.
9. If the item cannot be included, keep the previous maximum value.
10. Repeat until all items are processed.
11. Display the maximum value that can be obtained.
12. Stop.

---

## Example

**Input**

```text
Number of items: 4

Weights:
1 3 4 5

Values:
1 4 5 7

Knapsack Capacity:
7
