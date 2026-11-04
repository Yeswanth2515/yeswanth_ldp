package corejava;

import java.util.function.Predicate;
import java.util.function.Consumer;
import java.util.function.Function;
import java.util.function.Supplier;


// ==========================================
// 1. NO PARAMETER FUNCTIONAL INTERFACE
// ==========================================

@FunctionalInterface
interface Greeting {

    void greet();
}


// ==========================================
// 2. SINGLE PARAMETER FUNCTIONAL INTERFACE
// ==========================================

@FunctionalInterface
interface Message {

    void showMessage(String name);
}


// ==========================================
// 3. MULTIPLE PARAMETER FUNCTIONAL INTERFACE
// ==========================================

@FunctionalInterface
interface Calculator {

    int calculate(int a, int b);
}


public class LambdaDemo {

    public static void main(String[] args) {


        // ==================================
        // 1. LAMBDA WITH NO PARAMETERS
        // ==================================

        Greeting greeting =
                () -> System.out.println(
                    "Hello! Welcome to Java"
                );

        greeting.greet();



        // ==================================
        // 2. LAMBDA WITH SINGLE PARAMETER
        // ==================================

        Message message =
                name -> System.out.println(
                    "Hello " + name
                );

        message.showMessage("Yeswanth");



        // ==================================
        // 3. LAMBDA WITH MULTIPLE PARAMETERS
        // ==================================

        Calculator addition =
                (a, b) -> a + b;

        Calculator subtraction =
                (a, b) -> a - b;

        Calculator multiplication =
                (a, b) -> a * b;

        Calculator division =
                (a, b) -> a / b;


        System.out.println(
            "Addition: "
            + addition.calculate(10, 5)
        );

        System.out.println(
            "Subtraction: "
            + subtraction.calculate(10, 5)
        );

        System.out.println(
            "Multiplication: "
            + multiplication.calculate(10, 5)
        );

        System.out.println(
            "Division: "
            + division.calculate(10, 5)
        );



        // ==================================
        // 4. LAMBDA WITH MULTIPLE STATEMENTS
        // ==================================

        Calculator detailedAddition =
                (a, b) -> {

                    System.out.println(
                        "Adding " + a + " and " + b
                    );

                    int result = a + b;

                    return result;
                };


        System.out.println(
            "Detailed Addition: "
            + detailedAddition.calculate(20, 30)
        );



        // ==================================
        // BUILT-IN FUNCTIONAL INTERFACES
        // ==================================



        // ==================================
        // 5. PREDICATE
        // test()
        // ==================================

        Predicate<Integer> isAdult =
                age -> age >= 18;


        System.out.println(
            "Is Adult: "
            + isAdult.test(20)
        );



        // ==================================
        // 6. CONSUMER
        // accept()
        // ==================================

        Consumer<String> printName =
                name -> System.out.println(
                    "Name: " + name
                );


        printName.accept("Yeswanth");



        // ==================================
        // 7. FUNCTION
        // apply()
        // ==================================

        Function<Integer, Integer> square =
                number -> number * number;


        System.out.println(
            "Square: "
            + square.apply(5)
        );



        // ==================================
        // 8. SUPPLIER
        // get()
        // ==================================

        Supplier<String> welcomeMessage =
                () -> "Welcome to Java Lambdas";


        System.out.println(
            welcomeMessage.get()
        );
    }
}