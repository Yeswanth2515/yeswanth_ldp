package designpatterns.factory.calculator;

public class Main {

    public static void main(String[] args) {

        // BASIC CALCULATOR
        Calculator basic =
                CalculatorFactory.createCalculator("BASIC");

        System.out.println("BASIC CALCULATOR");

        System.out.println(
                "10 + 5 = " + basic.add(10, 5)
        );

        System.out.println(
                "10 - 5 = " + basic.subtract(10, 5)
        );

        System.out.println(
                "10 * 5 = " + basic.multiply(10, 5)
        );

        System.out.println(
                "10 / 5 = " + basic.divide(10, 5)
        );


        // SCIENTIFIC CALCULATOR
        ScientificCalculator scientific =
                (ScientificCalculator)
                CalculatorFactory.createCalculator("SCIENTIFIC");

        System.out.println("\nSCIENTIFIC CALCULATOR");

        System.out.println(
                "2 ^ 3 = " + scientific.power(2, 3)
        );

        System.out.println(
                "sqrt(25) = " + scientific.squareRoot(25)
        );

        System.out.println(
                "sin(90) = " + scientific.sin(90)
        );

        System.out.println(
                "cos(0) = " + scientific.cos(0)
        );


        // PROGRAMMER CALCULATOR
        ProgrammerCalculator programmer =
                (ProgrammerCalculator)
                CalculatorFactory.createCalculator("PROGRAMMER");

        System.out.println("\nPROGRAMMER CALCULATOR");

        System.out.println(
                "5 & 3 = " + programmer.and(5, 3)
        );

        System.out.println(
                "5 | 3 = " + programmer.or(5, 3)
        );

        System.out.println(
                "5 ^ 3 = " + programmer.xor(5, 3)
        );

        System.out.println(
                "5 << 1 = " + programmer.leftShift(5, 1)
        );

        System.out.println(
                "5 >> 1 = " + programmer.rightShift(5, 1)
        );
    }
}