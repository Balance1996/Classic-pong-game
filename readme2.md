# Project: Classic Pong Game — paddle.py

## 1. Project Objective

The `paddle.py` module introduces the `Barrier` class, which controls the movement of both the player's paddle and the computer-controlled paddle.

The player can move their paddle upwards or downwards to intercept and return the ball. Meanwhile, the CPU paddle tracks the ball's vertical position and attempts to intercept it using a randomized movement speed.

## 2. Class Initialization: `__init__()`

```python
class Barrier(Turtle):
    def __init__(self, x_position):
        super().__init__()
```

The `Barrier` class inherits from the `Turtle` class, allowing it to reuse existing Turtle methods instead of implementing them from scratch.

Within `__init__()`, `super().__init__()` invokes the parent class's initializer, giving each `Barrier` object access to inherited methods such as `shape()`, `color()`, `shapesize()`, `penup()`, `goto()` and `ycor()`.

The `x_position` parameter determines the horizontal position where each paddle will be created.

## 3. CPU Speed Randomization

```python
self.pixel_speed = [10, 20, 30, 40, 50]
self.cpu_speed = random.choice(self.pixel_speed)
```

Two instance attributes are introduced:

- `self.pixel_speed` stores a list of five possible movement speeds.
- `self.cpu_speed` randomly selects one value from the list using `random.choice()`.

This introduces different CPU difficulty levels because the computer paddle can move at different speeds.

The randomized speed is selected during object initialization and remains unchanged unless reassigned.

## 4. Paddle Appearance and Positioning

```python
self.shape("square")
self.color("white")
self.shapesize(stretch_len=1, stretch_wid=5)
self.penup()
self.goto(x_position, 0)
```

The paddle's appearance and initial position are established through the following operations:

1. `shape("square")` establishes the paddle's square shape.
2. `color("white")` makes the paddle white.
3. `shapesize(stretch_len=1, stretch_wid=5)` stretches the paddle vertically to create its rectangular appearance.
4. `penup()` prevents the paddle from drawing lines as it moves.
5. `goto(x_position, 0)` positions the paddle at its designated horizontal coordinate, with its initial vertical coordinate set to zero.

The `x_position` parameter allows two paddle objects to occupy different horizontal positions.

For example, the left paddle can be positioned at -350 and the right paddle at 350.

## 5. Player Paddle Movement: `paddle_up()`

The `paddle_up()` method controls the upward movement of the player's paddle.

```python
def paddle_up(self):
    y_new = self.ycor() + 50
    self.within_boundary(y_new)
```

Execution trace:

1. `self.ycor()` retrieves the paddle's current vertical coordinate.
2. `+ 50` calculates the new vertical coordinate, moving the paddle upwards.
3. `y_new` temporarily stores the calculated coordinate.
4. `self.within_boundary(y_new)` checks whether the proposed position falls within the permitted vertical range.

If the new coordinate is valid, the paddle moves to its new position.

The value 50 represents the movement increment, not physical momentum.

## 6. Player Paddle Movement: `paddle_down()`

The `paddle_down()` method performs the opposite operation by moving the player's paddle downwards.

```python
def paddle_down(self):
    y_new = self.ycor() - 50
    self.within_boundary(y_new)
```

Execution trace:

1. `self.ycor()` retrieves the paddle's current vertical coordinate.
2. `- 50` calculates the new vertical coordinate, moving the paddle downwards.
3. `y_new` stores the calculated result.
4. `self.within_boundary(y_new)` checks whether the proposed coordinate is valid.

If valid, the paddle moves downwards while maintaining its original horizontal coordinate.

## 7. Boundary Control: `within_boundary()`

The `within_boundary()` method acts as a helper function to prevent the paddle from moving beyond the permitted vertical limits of the screen.

```python
def within_boundary(self, y_new):
    if -260 < y_new < 260:
        self.goto(self.xcor(), y_new)
```

Execution trace:

1. The method receives `y_new` as an argument.
2. The conditional statement checks whether the proposed vertical coordinate falls between -260 and 260.
3. If the condition is true, `self.goto()` executes.
4. `self.xcor()` retrieves the paddle's existing horizontal coordinate.
5. `y_new` supplies the new vertical coordinate.

This allows the paddle to move vertically without changing its horizontal position.

The helper function also prevents unnecessary code repetition because both `paddle_up()` and `paddle_down()` reuse the same boundary-checking logic.

Note: The strict inequalities mean the paddle cannot reach exactly -260 or 260.

## 8. CPU Paddle Movement

Unlike the player's paddle, the CPU paddle moves using its randomized movement speed.

Two methods control its vertical movement.

### CPU upward movement

```python
def cpu_paddle_up(self):
    y_new = self.ycor() + self.cpu_speed
    self.within_boundary(y_new)
```

Execution trace:

1. `self.ycor()` retrieves the CPU paddle's current vertical coordinate.
2. `+ self.cpu_speed` calculates the new vertical coordinate.
3. `y_new` stores the calculated result.
4. `self.within_boundary(y_new)` checks whether the proposed position is valid.
5. If valid, the CPU paddle moves upwards.

### CPU downward movement

```python
def cpu_paddle_down(self):
    y_new = self.ycor() - self.cpu_speed
    self.within_boundary(y_new)
```

The downward movement follows the same logic, except the CPU speed is subtracted rather than added.

Both methods reuse the existing boundary-checking function.

## 9. CPU Decision-Making: `cpu_paddle(self, ball)`

This method introduces the CPU's decision-making logic.

```python
def cpu_paddle(self, ball):
    if ball.ycor() > self.ycor() + 10:
        self.cpu_paddle_up()
    elif ball.ycor() < self.ycor() - 10:
        self.cpu_paddle_down()
```

The method receives the `ball` object as an argument, allowing the CPU paddle to inspect the ball's current vertical coordinate.

### First condition

```python
if ball.ycor() > self.ycor() + 10:
    self.cpu_paddle_up()
```

This checks whether the ball is more than 10 pixels above the CPU paddle's current vertical position.

If the condition is true, the CPU paddle moves upwards.

### Second condition

```python
elif ball.ycor() < self.ycor() - 10:
    self.cpu_paddle_down()
```

This checks whether the ball is more than 10 pixels below the CPU paddle's current vertical position.

If the condition is true, the CPU paddle moves downwards.

### Understanding the 10-pixel tolerance

The 10-pixel tolerance creates a small dead zone around the paddle's current vertical position.

If the ball is within this range, neither condition is satisfied, and the CPU paddle remains stationary.

This prevents the CPU from constantly reacting to minor differences between the ball's vertical coordinate and its own.

### CPU decision trace

Assume the CPU paddle is currently at y-coordinate 100.

| Ball y-coordinate | CPU decision |
|---:|---|
| 150 | Move upwards |
| 120 | Move upwards|
|110  | 110==110 stay still|
| 105 | Stay still |
| 90 | Stay still |
| 70 | Move downwards |
| 40 | Move downwards |

The CPU continuously evaluates the ball's position as the game updates.

Its current implementation tracks the ball's position rather than predicting its future trajectory.

## 10. Overall Architecture

The `Barrier` class combines inherited Turtle functionality with custom movement and decision-making methods.

| Method | Responsibility |
|---|---|
| `__init__()` | Initialize paddle attributes and appearance |
| `paddle_up()` | Move the player's paddle upwards |
| `paddle_down()` | Move the player's paddle downwards |
| `within_boundary()` | Validate the proposed vertical coordinate |
| `cpu_paddle_up()` | Move the CPU paddle upwards |
| `cpu_paddle_down()` | Move the CPU paddle downwards |
| `cpu_paddle()` | Compare the ball's vertical position and determine CPU movement |

## 11. Programming Concepts Demonstrated

| Concept | Application |
|---|---|
| Inheritance | `Barrier(Turtle)` |
| Parent initialization | `super().__init__()` |
| Instance attributes | `self.pixel_speed`, `self.cpu_speed` |
| Randomization | `random.choice()` |
| Encapsulation | Organizing paddle behaviour inside a class |
| Helper functions | `within_boundary()` |
| Conditional statements | `if` and `elif` |
| Object interaction | Passing `ball` into `cpu_paddle()` |
| Coordinate manipulation | `ycor()` and `goto()` |

## 12. Key Takeaway

The interesting part of this implementation is how the same `Barrier` class supports two different controllers.

The human player relies on external keyboard input to control the paddle, while the CPU uses conditional logic to track the ball and determine its movement.

Both controllers reuse the same underlying movement and boundary infrastructure.

This demonstrates how object-oriented programming can organize different behaviours within a shared class while reducing code repetition.
