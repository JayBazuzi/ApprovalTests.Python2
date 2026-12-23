# AGENTS.md

A minimal approval testing library for Python 2.7, using only the standard library.

## Working rules

1. **Think before coding.**
   State assumptions.
   If a request is ambiguous or unclear, ask instead of guessing.
   Say when a simpler approach exists.
1. **Simplicity first.**
   Write the minimum code that solves the problem.
   No speculative features, abstractions, or configurability.
1. **Surgical changes.**
   Touch only what the request requires.
   Match the existing style.
   Remove only what your change made unused; mention other dead code without deleting it.
1. **Goal-driven execution.**
   Turn the task into a verifiable goal, such as a failing test to make pass, and loop until it is verified.

When asked to build or test, run `./build-and-test`, and run it before each commit.
