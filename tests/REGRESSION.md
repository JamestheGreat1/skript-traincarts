# v1.2.0 release gates

Use a disposable test world with no production guests. Use the **same legacy-profile candidate JAR** on both target Paper versions. Stop the server before replacing the addon; retain a backup of the existing plugin and world. Never downgrade an upgraded world.

## Automated checks

- Both Maven profiles compile with Java 21 target.
- All 24 launch math checks pass.
- Paper 1.21.11 starts with the repository's legacy plugins and the legacy candidate.
- Paper 26.3 starts with TrainCarts 2.0.5, BKCommonLib 2.0.6, Skript 2.17.2 and the same candidate.
- Skript loads all 147 launch patterns and the canonical event, expression, condition and effect syntax without parser errors.

These checks do not demonstrate that moving trains or player passengers behave correctly.

## Interactive checks

Run each row on both servers. Use straight test tracks in both north/south and east/west orientations, with stops and buffers, and initially no passengers. Verify the train's speed limit is high enough for each test.

| Check | Expected |
| --- | --- |
| [train] and [cart] skript signs | Trigger once for the correct train or cart entry |
| Unpowered normal sign | No trigger |
| Powered, inverted, always-powered signs | Native TrainCarts power semantics preserved |
| Stationary train, redstone toggles | Trigger only when power semantics permit and train/cart is present |
| Redstone with empty track | No trigger |
| Trigger name, line data, action, sign, rail, location, type | Values match the physical sign/event |
| Remote sign with exact train name, wildcard, no matches | One event per selected loaded train; no events for no matches |
| Remote wildcard, two trains with opposing headings, delayed relative launch | Each train uses its own heading |
| Cart vs train passengers, multiple carts | Cart sign returns only its cart's players; train sign returns all train players |
| Empty, has passengers, contains passengers, sign powered | Conditions reflect the selected event |
| Launch default, forward, backward | Existing relative direction behavior retained |
| Launch north, east, south, west without duration | Train uses requested direction when supported by the rail; test both aligned and opposite-facing tracks |
| Launch cardinal directions over blocks/seconds | Direction and acceleration follow the requested rail-aligned direction |
| Launch units bpt, bps, m/s, mph, kph, km/h | Conversion matches expected blocks/tick; 10 mph = 0.22352 bpt; 72 km/h = 1 bpt |
| Invalid numeric values | No launch action or queue mutation |
| Stop, reverse, eject, destroy | Correct target only; test destruction last |
| Restart and update notification | No linkage errors; notification permission behaves as declared |

For example, use isolated triggers such as:

```skript
on traincarts sign trigger "test-north":
    launch event-train north at 10 mph

on traincarts sign trigger "test-remote":
    wait 2 seconds
    launch event-train forward at 10 mph over 2 seconds
```

Record server build, Java version, plugin versions, candidate commit, logs, observed results, and whether each check passed. The maintainer approved merging after automated checks pass; complete the interactive checks before claiming full in-world behavior is verified. Report any regressions for follow-up patches. Intermediate Minecraft versions require separate evidence before claiming tested support.
