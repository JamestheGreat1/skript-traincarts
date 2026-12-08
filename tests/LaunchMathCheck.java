import com.james.skripttraincarts.util.LaunchMath;
import static com.james.skripttraincarts.util.LaunchMath.SpeedUnit.*;

public final class LaunchMathCheck {
    private static int checks;
    private static void check(boolean result) {
        checks++;
        if (!result) throw new AssertionError("Launch math check " + checks + " failed");
    }
    private static void near(double actual, double expected) {
        check(Math.abs(actual - expected) < 1e-10);
    }
    public static void main(String[] args) {
        near(LaunchMath.toBlocksPerTick(1, BPT), 1);
        near(LaunchMath.toBlocksPerTick(20, BPS), 1);
        near(LaunchMath.toBlocksPerTick(20, MPS), 1);
        near(LaunchMath.toBlocksPerTick(10, MPH), 0.22352);
        near(LaunchMath.toBlocksPerTick(72, KPH), 1);
        near(LaunchMath.toBlocksPerTick(-10, MPH), -0.22352);
        near(LaunchMath.toBlocksPerTick(0, BPT), 0);
        check(!Double.isFinite(LaunchMath.toBlocksPerTick(Double.NaN, BPT)));
        check(!Double.isFinite(LaunchMath.toBlocksPerTick(Double.POSITIVE_INFINITY, MPH)));
        check(LaunchMath.secondsToTicks(3) == 60);
        check(LaunchMath.secondsToTicks(0.075) == 2);
        check(LaunchMath.secondsToTicks(0) == 1);
        check(LaunchMath.secondsToTicks(-1) == 1);
        check(LaunchMath.secondsToTicks(Double.NaN) == -1);
        check(LaunchMath.secondsToTicks(Double.POSITIVE_INFINITY) == -1);
        check(LaunchMath.secondsToTicks(Double.NEGATIVE_INFINITY) == -1);
        check(LaunchMath.secondsToTicks(107374183) == -1);
        check(LaunchMath.secondsToTicks(Integer.MAX_VALUE / 20.0) == Integer.MAX_VALUE);
        near(LaunchMath.launchDistance(50), 50);
        near(LaunchMath.launchDistance(0), 0.01);
        near(LaunchMath.launchDistance(-2), 0.01);
        check(Double.isNaN(LaunchMath.launchDistance(Double.NaN)));
        check(Double.isNaN(LaunchMath.launchDistance(Double.POSITIVE_INFINITY)));
        check(Double.isNaN(LaunchMath.launchDistance(Double.NEGATIVE_INFINITY)));
        System.out.println("Passed " + checks + " launch math checks");
    }
}
