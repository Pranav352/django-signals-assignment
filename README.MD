# Django Signals Assignment

A Django project demonstrating the behavior of Django Signals and a custom Python iterable class through practical examples.

---

## Project Overview

This assignment explores the default behavior of Django Signals and verifies their execution using code examples and outputs.

The project contains separate Django apps for each question, making the implementation easy to understand and review.

---

## Questions Covered

### Question 1: Are Django Signals executed synchronously or asynchronously by default?

**Answer:** Django Signals are executed **synchronously** by default.

#### Proof

The signal handler contains a delay using `time.sleep()` and the view execution waits until the signal completes.

**Observed Output**

```text
View Started
Signal Started
Signal Finished
View Finished
```

**Conclusion**

The view does not continue execution until the signal handler finishes, proving that Django Signals are synchronous by default.

---

### Question 2: Do Django Signals run in the same thread as the caller?

**Answer:** Yes, Django Signals run in the **same thread** as the caller by default.

#### Proof

Thread information is printed from both the view and the signal handler.

**Observed Output**

```text
VIEW THREAD: Thread-1 (process_request_thread)
View Thread ID: 6190460000

Signal Thread: Thread-1 (process_request_thread)
Signal Thread ID: 6190460000
```

**Conclusion**

The thread name and thread ID are identical in both locations, proving that Django Signals execute in the same thread as the caller.

---

### Question 3: Do Django Signals run in the same database transaction as the caller?

**Answer:** Yes, Django Signals participate in the **same database transaction** as the caller by default.

#### Proof

A model instance is created inside a transaction block and an exception is raised afterward.

**Observed Output**

```text
Signal Executed
Exception: Signal Failed
Products in DB: 0
```

**Conclusion**

Although the signal executed, the transaction rollback removed all database changes. This demonstrates that the signal participated in the same database transaction.

---

### Question 4: Custom Classes in Python

#### Requirement

Create a Rectangle class that:

* Accepts `length` and `width` during initialization.
* Is iterable.
* Returns:

  * `{'length': value}`
  * `{'width': value}`

when iterated.

#### Implementation

```python
class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}
```

#### Example Output

```text
{'length': 10}
{'width': 5}
```

---

## Project Structure

```text
django-signals-assignment/
│
├── core/
│
├── Q1/
│   ├── models.py
│   ├── views.py
│   ├── signals.py
│   └── urls.py
│
├── Q2/
│   ├── models.py
│   ├── views.py
│   ├── signals.py
│   └── urls.py
│
├── Q3/
│   ├── models.py
│   ├── views.py
│   ├── signals.py
│   └── urls.py
│
├── Q4/
│   ├── rectangle.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Technology Stack

* Python 3
* Django
* SQLite
* Django Signals
* Object-Oriented Programming (OOP)

---

## Available URLs

| URL    | Description          |
| ------ | -------------------- |
| `/`    | Assignment Dashboard |
| `/Q1/` | Question 1 Solution  |
| `/Q2/` | Question 2 Solution  |
| `/Q3/` | Question 3 Solution  |
| `/Q4/` | Question 4 Solution  |

---

## Author

**Pranav Patel**

Python Developer | Django Enthusiast

---

## Key Learnings

* Django Signals execute synchronously by default.
* Django Signals run in the caller's thread.
* Django Signals participate in the caller's database transaction.
* Python objects can be made iterable using the `__iter__()` method.
