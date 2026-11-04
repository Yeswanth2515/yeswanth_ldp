package corejava;

public class VariablesDemo {

    public static void main(String[] args) {

        // =========================
        // Primitive Data Types
        // =========================

        byte age = 22;
        short year = 2026;
        int salary = 25000;
        long population = 1400000000L;

        float percentage = 85.5f;
        double price = 999.99;

        char grade = 'A';
        boolean isEmployee = true;

        System.out.println("--- Primitive Data Types ---");

        System.out.println("Byte value: " + age);
        System.out.println("Short value: " + year);
        System.out.println("Int value: " + salary);
        System.out.println("Long value: " + population);
        System.out.println("Float value: " + percentage);
        System.out.println("Double value: " + price);
        System.out.println("Char value: " + grade);
        System.out.println("Boolean value: " + isEmployee);


        // =========================
        // Non-Primitive / Reference Types
        // =========================

        String name = "Yeswanth";

        int[] marks = {85, 90, 78, 92};

        System.out.println("\n--- Non-Primitive Data Types ---");

        System.out.println("String: " + name);

        System.out.println("First mark: " + marks[0]);
        System.out.println("Second mark: " + marks[1]);
    }
}