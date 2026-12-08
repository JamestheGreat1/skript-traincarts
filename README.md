# skript-traincarts

A Skript addon that exposes the TrainCarts API to Skript.

Create custom TrainCarts trigger signs, launch trains, control ride behavior, and build fully scripted attractions without writing Java.

---

## Features

- Custom TrainCarts sign trigger event
- Access the triggering train, cart, passengers, sign, and rail
- Launch trains
- Stop, reverse, and destroy trains
- Eject passengers
- Full TrainCarts redstone behavior
- Supports TrainCarts launch units (mph, kph, bpt, etc.)

---

## Requirements

- Paper 1.21.11 and 26.3 (startup and Skript syntax verified on both; in-world train behavior still pending manual regression testing).
- Java 21 for the legacy Paper server; Java 25 for Paper 26.3. The addon itself targets Java 21.
- Skript, TrainCarts and BKCommonLib versions compatible with your server.

The legacy and modern build profiles are described below. A successful compile alone does not establish server compatibility.

---

## Installation

1. Install:
   - Skript
   - TrainCarts
   - BKCommonLib

2. Place `skript-traincarts.jar` into your plugins folder.

3. Restart the server.

---

[![SkriptHubViewTheDocs](http://skripthub.net/static/addon/ViewTheDocsButton.png)](http://skripthub.net/docs/?addon=skript-traincarts)

---

# Creating a Skript Trigger Sign

```
[train]
skript
dispatch
```

or

```
[cart]
skript
photo
```

The third line becomes the trigger.

---

# Events

```vb
on traincarts sign trigger:
```

```vb
on traincarts sign trigger "dispatch":
```

---

# Expressions

## Event

```vb
event-train
event-cart
event-passengers

event-trigger
event-data

event-action

event-sign
event-rail

event-sign-type
```

## Sign

```vb
line 1 of traincarts sign
line 2 of traincarts sign
line 3 of traincarts sign
line 4 of traincarts sign
```

---

# Effects

## Train Control

```vb
stop event-train

reverse event-train

destroy event-train
```

## Launch

```vb
launch event-train at 10 mph

launch event-train at 20 mph over 3 seconds

launch event-train at 20 mph over 50 blocks
```

Supported units:

- bpt
- bps
- m/s
- mph
- kph
- km/h

---

## Passenger Control

```vb
eject event-passengers
```

---

# Conditions

```vb
if event-train is empty:

if event-train has passengers:

if event-sign is powered:
```

---

# Examples

## Dispatch

```vb
on traincarts sign trigger "dispatch":
    wait 2 seconds
    launch event-train at 18 mph over 25 blocks
```

## Achievement

```vb
on traincarts sign trigger "achievement":
    loop event-passengers:
        grantAchievement(loop-player, event-data)
```

## Emergency Stop

```vb
on traincarts sign trigger "estop":
    stop event-train
```

## Photo

```vb
on traincarts sign trigger "photo":
    loop event-passengers:
        # Your photo plugin here
```

---

# Development

Both build profiles produce a Java 21 JAR; use the legacy-profile JAR for distribution.

```sh
# Default: legacy APIs from libs/
mvn -Plegacy clean verify

# Pinned modern dependencies from Modrinth
mvn -Pmodern clean verify
```

Both profiles use the Paper 1.21.11 API as the compile-time baseline. Modern dependencies are TrainCarts 2.0.5, BKCommonLib 2.0.6 and Skript 2.17.2, resolved by immutable Modrinth version IDs. The legacy profile uses the checked-in JARs (or another absolute directory supplied with `-Ddependency.dir=/path/to/libs`) named `TrainCarts.jar`, `BKCommonLib.jar` and `Skript.jar`.

GitHub Actions builds both profiles, runs numeric regression checks, and boots both Paper versions using the same legacy-profile JAR. Manual in-world testing remains outstanding; test on a disposable server before deploying to production.

```sh
mkdir -p /tmp/launch-check
javac --release 21 -d /tmp/launch-check src/main/java/com/james/skripttraincarts/util/LaunchMath.java tests/LaunchMathCheck.java
java -cp /tmp/launch-check LaunchMathCheck
```

See [runtime regression checklist](tests/REGRESSION.md) for the release gates. Minecraft 26.2 and 26.1.x are additional targets, not independently verified versions.

---

# License

MIT License
