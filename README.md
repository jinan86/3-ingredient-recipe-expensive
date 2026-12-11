# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/jinan86/3-ingredient-recipe-expensive/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/jinan86/3-ingredient-recipe-expensive/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Entry for [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/c/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f) on make.fun.

## The line

> Brown 3 tbsp butter until nutty, scramble 6 eggs low and slow in it, finish with flaky salt — silky custardy eggs that taste like a Paris bistro breakfast.

Butter, eggs, flaky salt — three ingredients, and the trick is browning the butter first: nutty, golden, and suddenly the humblest scramble tastes like a Paris bistro breakfast.

## How to run

```bash
python3 main.py
```

This writes the one-line entry (157 characters) to `/output/entry.txt`. It is fully deterministic: two runs produce byte-identical output.

## How it works

`main.py` (pure Python 3.13 stdlib only: `os`) holds the line, validates it (exactly one line, 1–160 UTF-8 characters, not only whitespace), then writes it to `/output/entry.txt`.
