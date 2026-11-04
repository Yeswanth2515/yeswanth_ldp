package corejava;

public class MethodsDemo {

    // 1. No parameters and no return value
    static void greet() {
        System.out.println("Hello, Welcome to Java!");
    }


    // 2. Parameters and no return value
    static void displayName(String name) {
        System.out.println("Name: " + name);
    }


    // 3. Parameters and return value
    static int add(int a, int b) {
        return a + b;
    }


    // 4. No parameters but returns a value
    static int getNumber() {
        return 100;
    }


    // 5. Method Overloading
    static int add(int a, int b, int c) {
        return a + b + c;
    }


    static double add(double a, double b) {
        return a + b;
    }


    public static void main(String[] args) {

        System.out.println("--- No Parameters and No Return Value ---");

        greet();


        System.out.println("\n--- Parameters and No Return Value ---");

        displayName("Yeswanth");


        System.out.println("\n--- Parameters and Return Value ---");

        int result = add(10, 20);

        System.out.println("Addition: " + result);


        System.out.println("\n--- No Parameters but Return Value ---");

        int number = getNumber();

        System.out.println("Returned Number: " + number);


        System.out.println("\n--- Method Overloading ---");

        int twoNumbers = add(10, 20);

        int threeNumbers = add(10, 20, 30);

        double decimalNumbers = add(10.5, 20.5);

        System.out.println("Two integers: " + twoNumbers);
        System.out.println("Three integers: " + threeNumbers);
        System.out.println("Two doubles: " + decimalNumbers);
    }
}