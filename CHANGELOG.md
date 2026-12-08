# Changelog

## v1.2.0

- Paper 1.21.11 and 26.3 startup and Skript syntax checks pass with one Java 21 addon JAR; interactive train regression testing remains outstanding.
- Fix immediate cardinal-direction launches.
- Resolve remote relative launch directions against the selected train.
- Reject non-finite launch values and prevent tick-count overflow.
- Declare the direct BKCommonLib dependency and update-notification permission; correct the project URL.
- Add dual dependency builds, launch math checks and Paper startup/parser smoke tests.

## v1.1.0

- Remote-control trigger signs, including exact names and wildcard selectors.
- Asynchronous update checker and clickable update notifications.

## v1.0.0

Initial Release

### Events

- TrainCarts Sign Trigger Event

### Expressions

- event-train
- event-cart
- event-passengers
- event-trigger
- event-data
- event-action
- event-sign
- event-rail
- event-sign-type

### Effects

- launch event-train
- stop event-train
- reverse event-train
- destroy event-train
- eject event-passengers

### Conditions

- event-train is empty
- event-train has passengers
- event-sign is powered
