package com.james.skripttraincarts.util;

/** Numeric conversions shared by launch effects; no server dependencies. */
public final class LaunchMath {
    private LaunchMath() {}

    public enum SpeedUnit { BPT, BPS, MPS, MPH, KPH }

    public static double toBlocksPerTick(double value, SpeedUnit unit) {
        return switch (unit) {
            case BPT -> value;
            case BPS, MPS -> value / 20.0;
            case MPH -> (value * 0.44704) / 20.0;
            case KPH -> (value / 3.6) / 20.0;
        };
    }

    /** Returns -1 for non-finite or unrepresentable durations. */
    public static int secondsToTicks(double seconds) {
        if (!Double.isFinite(seconds)) return -1;
        long ticks = Math.round(seconds * 20.0);
        if (ticks > Integer.MAX_VALUE) return -1;
        return (int) Math.max(1L, ticks);
    }

    public static double launchDistance(double blocks) {
        return Double.isFinite(blocks) ? Math.max(0.01, blocks) : Double.NaN;
    }
}
