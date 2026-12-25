# Exercism Solved Solutions

A collection of completed Exercism exercises and separate Python practice, focused on problem-solving, computational thinking, and algorithmic thinking.

## Focus areas

- Python fundamentals: variables, functions, and core data structures.
- Algorithms and problem-solving: break problems down and select clear approaches.
- Computational thinking: decompose tasks, recognize patterns, and reason through solutions.
- Coding-interview preparation is a future focus; no interview-practice solutions are currently included.

## Repository layout

```text
.
├── .gitignore
├── README.md
├── exercism/
│   ├── cpp/
│   │   └── hello-world/1/
│   │       ├── hello_world.cpp
│   │       └── hello_world.h
│   └── python/
│       ├── armstrong-numbers/1/armstrong_numbers.py
│       ├── black-jack/1/
│       │   ├── black_jack.py
│       │   └── test_black_jack.py
│       ├── bob/1/bob.py
│       ├── card-games/
│       │   ├── 1/lists.py
│       │   ├── 2/lists.py
│       │   └── 3/lists.py
│       ├── collatz-conjecture/1/collatz_conjecture.py
│       ├── darts/1/darts.py
│       ├── grains/1/grains.py
│       ├── isbn-verifier/1/isbn_verifier.py
│       ├── isogram/1/isogram.py
│       ├── leap/1/leap.py
│       ├── little-sisters-vocab/
│       │   ├── 1/strings.py
│       │   └── 2/strings.py
│       ├── pangram/1/pangram.py
│       ├── perfect-numbers/1/perfect_numbers.py
│       ├── pig-latin/1/pig_latin.py
│       ├── raindrops/1/raindrops.py
│       ├── resistor-color/1/resistor_color.py
│       ├── resistor-color-duo/1/resistor_color_duo.py
│       ├── reverse-string/1/reverse_string.py
│       └── triangle/1/triangle.py
└── practice/
    └── python/
        └── guessing-game/guess_game.py
```

## Progress

**Exercism Python - 19 exercises, 21 iterations:** armstrong-numbers, black-jack, bob, card-games (iterations 1-3), collatz-conjecture, darts, grains, isbn-verifier, isogram, leap, little-sisters-vocab (iterations 1-2), pangram, perfect-numbers, pig-latin, raindrops, resistor-color, resistor-color-duo, reverse-string, and triangle.

**Exercism C++ - 1 exercise:** hello-world (iteration 1).

## Running locally

From the repository root, run the committed Blackjack tests or the standalone guessing game with Python:

```bash
python exercism/python/black-jack/1/test_black_jack.py
python practice/python/guessing-game/guess_game.py
```

Blackjack is the only exercise with a test file committed here. The other Exercism solutions are generally validated with the corresponding Exercism test suite, which is not included in this repository; use the exercise's tests and instructions in your local Exercism workspace.

## Updating progress

Add an exercise to the progress list after completing and verifying its solution. List each exercise once, note its completed iterations, and update the exercise and iteration totals; add a separate entry for any new language.

## Other practice

[`guess_game.py`](practice/python/guessing-game/guess_game.py) is a standalone number-guessing game, not an Exercism exercise.
