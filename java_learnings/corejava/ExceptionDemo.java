package corejava;

public class ExceptionDemo {

    public static void main(String[] args) {

        // ==================================
        // ArithmeticException
        // ==================================

        try {

            int result = 10 / 0;

            System.out.println(result);

        } catch (ArithmeticException e) {

            System.out.println(
                "Cannot divide by zero"
            );
        }


        // ==================================
        // Array exception
        // ==================================

        try {

            int[] numbers = {10, 20, 30};

            System.out.println(numbers[5]);

        } catch (ArrayIndexOutOfBoundsException e) {

            System.out.println(
                "Invalid array index"
            );
        }


        // ==================================
        // NumberFormatException
        // ==================================

        try {

            int number =
                Integer.parseInt("Java");

            System.out.println(number);

        } catch (NumberFormatException e) {

            System.out.println(
                "Invalid number format"
            );
        }


        // ==================================
        // finally
        // ==================================

        try {

            System.out.println(
                "Performing operation"
            );

        } finally {

            System.out.println(
                "Operation completed"
            );
        }


        // ==================================
        // Custom validation using throw and throws
        // ==================================

        try {

            validateAge(15);

        } catch (IllegalArgumentException e) {

            System.out.println(e.getMessage());
        }
    }


    static void validateAge(int age) throws IllegalArgumentException {

        if (age < 18) {

            throw new IllegalArgumentException(
                "Age must be at least 18"
            );
        }

        System.out.println("Valid age");
    }
}