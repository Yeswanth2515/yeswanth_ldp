package designpatterns.factory.calculator;

public class ScientificCalculator extends BasicCalculator {

    public double power(double base, double exponent) {
        return Math.pow(base, exponent);
    }

    public double squareRoot(double number) {
        if (number < 0) {
            throw new ArithmeticException(
                    "Cannot calculate square root of a negative number"
            );
        }

        return Math.sqrt(number);
    }

    public double sin(double angleInDegrees) {
        return Math.sin(Math.toRadians(angleInDegrees));
    }

    public double cos(double angleInDegrees) {
        return Math.cos(Math.toRadians(angleInDegrees));
    }
}