#!/usr/bin/env python3
"""Apriori frequent itemset mining."""
import sys, json
from itertools import combinations

def apriori(transactions, min_support):
    items = set()
    for t in transactions: items.update(t)
    freq = {}; k = 1
    candidates = [frozenset([i]) for i in items]
    while candidates:
        counts = {c: 0 for c in candidates}
        for t in transactions:
            ts = set(t)
            for c in candidates:
                if c.issubset(ts): counts[c] += 1
        current = {c: cnt/len(transactions) for c, cnt in counts.items() if cnt/len(transactions) >= min_support}
        if not current: break
        freq.update(current); k += 1
        prev = list(current.keys())
        candidates = []
        for i in range(len(prev)):
            for j in range(i+1, len(prev)):
                union = prev[i] | prev[j]
                if len(union) == k and union not in candidates:
                    candidates.append(union)
    return freq

def main():
    if "--demo" in sys.argv:
        txns = [["bread","milk"],["bread","diaper","beer","eggs"],["milk","diaper","beer","cola"],
                ["bread","milk","diaper","beer"],["bread","milk","diaper","cola"]]
        ms = 0.4
    else:
        data = json.loads(sys.stdin.read())
        txns = data["transactions"]; ms = data.get("min_support", 0.3)
    freq = apriori(txns, ms)
    print(f"Frequent itemsets (min_support={ms}):")
    for itemset, sup in sorted(freq.items(), key=lambda x: (-len(x[0]), -x[1])):
        print(f"  {set(itemset)}: {sup:.2%}")

if __name__ == "__main__":
    main()
