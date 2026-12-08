Readme for pongball.py

# Project: Classic Pong Game

## 1. Project Objective

The objective of this project is to recreate the classic Pong game using Python's Turtle graphics module.

The game involves two players, each controlling a paddle on opposite sides of the screen. Their goal is to prevent the ball from crossing their respective boundaries by hitting it with their paddle and returning it towards their opponent.

If the ball crosses the left boundary, the right player is awarded one point. Conversely, if the ball crosses the right boundary, the left player receives one point.

The game ends when either player reaches a score of 10.

## 2. Methodology

Although it is possible to implement the entire game within a single Python file, I chose to use Object-Oriented Programming (OOP) to organise the project into separate classes, each with its own responsibilities.

The project is divided into three main classes:

- **Barrier:** Handles paddle creation, movement, boundary restrictions and CPU behaviour.
- **Ball:** Handles ball movement, wall collisions, paddle collisions and resetting the ball.
- **Scoreboard:** Manages player scores, displays the scoreboard and checks whether the game has ended.

These classes are organised into separate Python files, while `classicpongmain.py` acts as the main program that imports and coordinates them.

This modular approach makes the code easier to organise, understand, maintain and expand.

### 2.1 OOP File Organisation

| Python file | Responsibilities |
|---|---|
| `pongball.py` | Ball mechanics, movement, resetting, wall collision detection, paddle collision detection and direction reversal. |
| `paddle.py` | Human and CPU paddle movement, boundary restrictions and random CPU speed selection. |
| `scoreboardpong.py` | Score initialisation, scoreboard display, clearing and updating scores, and checking game conditions. |
| `classicpongmain.py` | Main program responsible for creating objects, importing classes, coordinating interactions and running the game loop. |

# 3. Ball Class – `pongball.py`

## 3.1 Initialisation and Inheritance

I created a class called `Ball` that inherits from the `Turtle` class.

Within the initialisation method, I use `super().__init__()` to initialise the parent Turtle class. This allows the `Ball` object to inherit and use Turtle methods directly through `self`, such as `self.goto()`, without having to create a separate Turtle instance.

I initialise the ball's horizontal and vertical movement values, `x_move` and `y_move`, to 20. These values determine how far the ball travels along each axis during an update.

I then assign the ball a circular shape and red colour. The `stretch_wid` and `stretch_len` values are both set to 1 to maintain its default size.

Finally, I use `penup()` before `goto()` to prevent the Turtle from drawing an unnecessary line when the ball moves to its starting position.

## 3.2 Wall Collision – `rebound_collision()`

The `rebound_collision()` method checks whether the ball has reached the upper or lower boundary of the screen by examining its y-coordinate.

When the ball reaches either boundary, its vertical movement (`y_move`) is multiplied by -1. This reverses its vertical direction, causing the ball to bounce away from the wall.

The screen height is 600 pixels, giving a vertical range from -300 to 300.

In this project, I use 280 and -280 as the collision thresholds.

The calculation is:

```python
600 / 2 - 10 - 10 = 280
```

The first 10 pixels account for the ball's radius, while the additional 10 pixels provide a safety margin.

### Tracing wall collision

**Upper wall example:**

Suppose the ball reaches the coordinate `(380, 281)` while travelling upwards with `y_move = 20`.

The collision condition is satisfied, so the vertical movement is reversed:

```python
self.y_move *= -1
```

The movement changes from `+20` to `-20`. On the next movement update, the ball travels downwards.

**Lower wall example:**

Suppose the ball reaches `(380, -283)` while travelling downwards with `y_move = -20`.

The vertical movement is reversed from `-20` to `+20`, causing the ball to travel upwards on its next movement update.

| Boundary | Location | Current coordinate | Initial `y_move` | Reversed `y_move` | Next y-coordinate |
|---:|---|---|---:|---:|---:|
| 280 | Upper wall | (380, 281) | +20 | -20 | 261 |
| -280 | Lower wall | (380, -283) | -20 | +20 | -263 |

This demonstrates how multiplying the vertical movement value by -1 changes the ball's direction of travel.

## 3.3 Ball Movement – `ball_move()`

The `ball_move()` method controls the movement of the ball across the screen.

I use two variables for each axis:

- `x_old` stores the ball's current horizontal coordinate.
- `x_new` calculates its next horizontal coordinate by adding `x_move` to the current position.

The same principle applies to the vertical coordinates using `y_old` and `y_new`.

The movement follows these formulas:

```python
x_new = x_old + x_move
y_new = y_old + y_move
```

For example, if the ball starts at coordinate `(0, 0)` and both movement values are 20, its next position becomes `(20, 20)`.

| Current x (`x_old`) | New x (`x_new`) | Current y (`y_old`) | New y (`y_new`) |
|---:|---:|---:|---:|
| 0 | 20 | 0 | 20 |

This process repeats during the game loop, allowing the ball to move continuously across the screen.

The key principle is that the next position is calculated by adding the movement increment to the previous position.

## 3.4 Ball Reset – `reset_ball()`

The `reset_ball()` method is called when the ball crosses either the left or right boundary of the screen.

It performs two actions:

1. Returns the ball to the centre of the screen at `(0, 0)`.
2. Multiplies `x_move` by -1 to reverse the horizontal direction.

The direction reversal depends on the ball's previous horizontal movement.

For example, when the ball crosses the right boundary, its horizontal movement is positive. Multiplying it by -1 changes the direction to negative, sending the ball towards the left side when the next round begins.

Conversely, when the ball crosses the left boundary, its horizontal movement is negative. Multiplying it by -1 changes the direction to positive, sending the ball towards the right side.

| Previous direction | `x_move` before reset | `x_move` after reset | New direction |
|---|---:|---:|---|
| Right | +20 | -20 | Left |
| Left | -20 | +20 | Right |

In this implementation, the ball is sent towards the player who scored the previous point, as its direction is reversed from the side where it crossed the boundary.

## 3.5 Ball-Paddle Collision – `ball_paddle_collision(paddle)`

The final method in the `Ball` class is `ball_paddle_collision()`, which accepts a `paddle` parameter.

This parameter allows the method to receive either the left or right paddle object, making it possible to reuse the same collision-detection logic for both sides of the screen.

The collision detection relies on three conditions:

**Right paddle collision:**

1. `paddle.xcor() > 0` checks whether the paddle is positioned on the right side of the screen.
2. `self.x_move > 0` checks whether the ball is travelling towards the right paddle.
3. `self.distance(paddle) < 50` checks whether the distance between the ball and paddle is below the collision threshold.

When all three conditions are satisfied, the `if` block executes. The ball's horizontal movement is multiplied by -1, reversing its direction.

**Left paddle collision:**

The `elif` branch applies the opposite conditions:

1. `paddle.xcor() < 0` checks whether the paddle is positioned on the left side.
2. `self.x_move < 0` checks whether the ball is travelling towards the left paddle.
3. `self.distance(paddle) < 50` checks whether the ball is sufficiently close to the paddle.

If all three conditions are satisfied, the horizontal movement is reversed in the same way.

The value of 50 pixels serves as a nominal distance threshold for collision detection. It provides a simple way to determine when the ball is close enough to a paddle to trigger a rebound.

### Tracing the collision conditions

To understand how the method validates a collision, I examined three different scenarios.

#### Scenario 1: Right paddle collision

**Initial conditions:**

- Right paddle x-coordinate: `380`
- Ball x-coordinate: `350`
- Ball horizontal movement: `+20`
- Distance between ball and paddle: `30`

| Condition | Evaluation | Result | Explanation |
|---|---|---|---|
| `paddle.xcor() > 0` | `380 > 0` | True | Paddle is positioned on the right side. |
| `self.x_move > 0` | `20 > 0` | True | Ball is travelling towards the right paddle. |
| `self.distance(paddle) < 50` | `30 < 50` | True | Ball is within the collision threshold. |

**Outcome: Collision triggered.**

Since all three conditions are satisfied, the `if` block executes:

```python
self.x_move *= -1
```

The ball's horizontal movement changes from `+20` to `-20`. The ball now travels towards the left.

#### Scenario 2: Left paddle collision

**Initial conditions:**

- Left paddle x-coordinate: `-380`
- Ball x-coordinate: `-350`
- Ball horizontal movement: `-20`
- Distance between ball and paddle: `30`

| Condition | Evaluation | Result | Explanation |
|---|---|---|---|
| `paddle.xcor() < 0` | `-380 < 0` | True | Paddle is positioned on the left side. |
| `self.x_move < 0` | `-20 < 0` | True | Ball is travelling towards the left paddle. |
| `self.distance(paddle) < 50` | `30 < 50` | True | Ball is within the collision threshold. |

**Outcome: Collision triggered.**

Since all three conditions are satisfied, the `elif` block executes:

```python
self.x_move *= -1
```

The ball's horizontal movement changes from `-20` to `+20`. The ball now travels towards the right.

#### Scenario 3: Right paddle proximity without collision

**Initial conditions:**

- Right paddle x-coordinate: `380`
- Ball x-coordinate: `350`
- Ball horizontal movement: `-20`
- Distance between ball and paddle: `30`

| Condition | Evaluation | Result | Explanation |
|---|---|---|---|
| `paddle.xcor() > 0` | `380 > 0` | True | Paddle is positioned on the right side. |
| `self.x_move > 0` | `-20 > 0` | False | Ball is travelling away from the right paddle. |
| `self.distance(paddle) < 50` | `30 < 50` | True | Ball is within the collision threshold. |

**Outcome: No collision triggered.**

Although the ball is within 50 pixels of the right paddle, the direction condition is False. Therefore, the first `if` block is not executed.

The `elif` block is also not executed because the paddle is positioned on the right side, not the left.

The ball continues travelling towards the left without reversing its horizontal direction.

### Collision detection summary

These three scenarios demonstrate that the collision method does not rely on distance alone. Instead, it combines three conditions:

1. **Paddle position:** Identifies which paddle is being checked.
2. **Ball direction:** Determines whether the ball is travelling towards that paddle.
3. **Distance threshold:** Determines whether the ball is sufficiently close.

By combining these conditions, the method makes collision detection more selective and prevents unnecessary direction reversals.

The distance calculation uses the straight-line distance between the centres of the two Turtle objects. Therefore, the 50-pixel threshold is an approximation rather than precise geometric collision detection.

This approach provides a straightforward way to implement paddle collision mechanics in my Pong project.
