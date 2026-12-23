# ==============================================================================
# Lesson 103 - OOP Part 1: Intro (Notes & Mental Model)
# ==============================================================================
#
# 1. What is OOP?
#    - Object-Oriented Programming is a code-organization paradigm, not a
#      programming language or a replacement for functions and modules.
#    - It co-locates data (attributes/state) and operations (methods) inside
#      a single unit instead of scattering them across dicts, lists, and
#      standalone functions.
#
# 2. Class vs. Object (Blueprint vs. Instance):
#    - Class: A template or blueprint (like an architectural plan).
#    - Object / Instance: A concrete runtime entity built from a class with
#      its own state.
#    - Multiple independent objects can be instantiated from the same class.
#
# 3. Practical benefits:
#    - Reduces duplication and improves maintainability as codebases grow.
#    - Centralizes invariants and validation rules around state.
#    - Scales better in medium-to-large codebases (APIs, scrapers, CLI tools).
#
# 4. When not to use OOP:
#    - Small scripts or stateless helper functions.
#    - Wrapping everything in classes just to use OOP (over-engineering).
#
# 5. Connection to prior topics:
#    - Decorators wrap or extend callable behavior; OOP structures state and
#      behavior together.
#    - Next up: defining a class, __init__, and self.
# ==============================================================================