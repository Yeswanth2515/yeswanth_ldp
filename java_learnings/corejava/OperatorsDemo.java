package corejava;

public class OperatorsDemo {

    public static void main(String[] args) {

        int a = 10;
        int b = 5;

        // Arithmetic operators
        System.out.println("Addition: " + (a + b));
        System.out.println("Subtraction: " + (a - b));
        System.out.println("Multiplication: " + (a * b));
        System.out.println("Division: " + (a / b));
        System.out.println("Remainder: " + (a % b));

        // Relational operators
        System.out.println("a > b: " + (a > b));
        System.out.println("a == b: " + (a == b));
        System.out.println("a != b: " + (a != b));

        // Logical operators
        boolean condition1 = a > b;
        boolean condition2 = b > 0;

        System.out.println("AND: " + (condition1 && condition2));
        System.out.println("OR: " + (condition1 || condition2));
        System.out.println("NOT: " + (!condition1));

        // Increment and decrement
        a++;
        b--;

        System.out.println("After increment a: " + a);
        System.out.println("After decrement b: " + b);
    }
}