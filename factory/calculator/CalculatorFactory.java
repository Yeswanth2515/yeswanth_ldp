package designpatterns.factory.calculator;

public class CalculatorFactory {

    public static Calculator createCalculator(String mode) {

        if (mode == null) {
            throw new IllegalArgumentException(
                    "Calculator mode cannot be null"
            );
        }

        switch (mode.toUpperCase()) {

            case "BASIC":
                return new BasicCalculator();

            case "SCIENTIFIC":
                return new ScientificCalculator();

            case "PROGRAMMER":
                return new ProgrammerCalculator();

            default:
                throw new IllegalArgumentException(
                        "Invalid calculator mode: " + mode
                );
        }
    }
}