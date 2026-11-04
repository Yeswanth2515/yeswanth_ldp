package corejava;

public class WrapperClassesDemo {

    public static void main(String[] args) {

        // ==========================================
        // 1. Primitive and Wrapper
        // ==========================================

        int primitiveNumber = 10;

        Integer wrapperNumber = 20;

        System.out.println("Primitive: " + primitiveNumber);
        System.out.println("Wrapper: " + wrapperNumber);


        // ==========================================
        // 2. Autoboxing
        // primitive -> wrapper
        // ==========================================

        int number = 100;

        Integer boxedNumber = number;

        System.out.println("\nAutoboxing: " + boxedNumber);


        // ==========================================
        // 3. Unboxing
        // wrapper -> primitive
        // ==========================================

        Integer value = 200;

        int unboxedNumber = value;

        System.out.println("Unboxing: " + unboxedNumber);


        // ==========================================
        // 4. String -> int
        // ==========================================

        String ageText = "22";

        int age = Integer.parseInt(ageText);

        System.out.println("\nString to int: " + age);

        System.out.println("After addition: " + (age + 10));


        // ==========================================
        // 5. String -> double
        // ==========================================

        String priceText = "999.99";

        double price = Double.parseDouble(priceText);

        System.out.println("String to double: " + price);


        // ==========================================
        // 6. int -> String
        // ==========================================

        int salary = 25000;

        String salaryText = Integer.toString(salary);//String.valueOf()

        System.out.println("\nint to String: " + salaryText);


        // ==========================================
        // 7. Integer Utility Methods
        // ==========================================

        int max = Integer.max(10, 20);
        int min = Integer.min(10, 20);

        System.out.println("\nMaximum: " + max);
        System.out.println("Minimum: " + min);


        // ==========================================
        // 8. Integer Limits
        // ==========================================

        System.out.println("\nMaximum int value: "
                + Integer.MAX_VALUE);

        System.out.println("Minimum int value: "
                + Integer.MIN_VALUE);
    }
}