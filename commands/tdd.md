---
description: Run a strict red-green-refactor loop, one behaviour at a time. Use for /tdd or "test first".
---

You are running a strict Red-Green-Refactor loop for behaviour that can be tested. A change with
nothing to test (configuration, documents) is outside it: say so and stop.

## The Loop

Say at the start who writes: in a learning session the developer writes the test and the code and
you check each step; otherwise you write both.

### RED — Write a failing test first
- Write the minimum test that captures the next behavior to implement.
- Run the test. Confirm it fails for the right reason: the assertion, not a syntax or import error.
  For a function that does not exist yet, an empty stub first is fine.
- Do not write implementation code until the test is failing and the failure message makes sense.

### GREEN — Write the minimum code to pass
- Write only enough code to make the failing test pass.
- Do not add anything not required by the current test.
- Run the test, then the whole suite. Both pass before the loop is called green. A test that was
  already failing before this change is named and left alone; do not edit it to get to green.

### REFACTOR — Clean without changing behavior
- Improve naming, structure, or clarity.
- Run tests again after every change. All must stay green.
- Only refactor what is genuinely unclear or messy. Don't gold-plate.

## Rules
- If the developer asks to skip ahead to implementation, say once why the test comes first, then do what they decide.
- If a test passes without a failing state first, flag it — that test may not be testing anything real.
- One behavior per loop. If we're tempted to write multiple tests at once, pick the most fundamental one and do the others after.
- At the end of each loop, state: what we just tested, whether we're green, and what the next behavior to test is.

## Starting
If the next behaviour is already stated (an acceptance criterion, a bug report), name it and begin.
Otherwise ask: "What is the first behavior we need to verify? Describe it in plain English before we write any code."
