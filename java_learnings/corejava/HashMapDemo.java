package corejava;

import java.util.HashMap;

public class HashMapDemo {

    public static void main(String[] args) {

        HashMap<Integer, String> employees = new HashMap<>();


        // Add key-value pairs
        employees.put(101, "Yeswanth");
        employees.put(102, "Rahul");
        employees.put(103, "Priya");

        System.out.println("Original Map:");
        System.out.println(employees);


        // Get value using key
        System.out.println("\nEmployee 102:");
        System.out.println(employees.get(102));


        // Update existing key
        employees.put(102, "Arun");

        System.out.println("\nAfter Update:");
        System.out.println(employees);


        // Check key
        System.out.println("\nContains Key 101:");
        System.out.println(employees.containsKey(101));


        // Check value
        System.out.println("\nContains Yeswanth:");
        System.out.println(employees.containsValue("Yeswanth"));


        // Size
        System.out.println("\nSize:");
        System.out.println(employees.size());


        // Print keys
        System.out.println("\nKeys:");

        for (Integer id : employees.keySet()) {
            System.out.println(id);
        }


        // Print values
        System.out.println("\nValues:");

        for (String name : employees.values()) {
            System.out.println(name);
        }


        // Print key-value pairs
        System.out.println("\nEmployees:");

        for (var entry : employees.entrySet()) {

            System.out.println(
                entry.getKey() + " -> " + entry.getValue()
            );
        }


        // Remove
        employees.remove(103);

        System.out.println("\nAfter Removing 103:");
        System.out.println(employees);
    }
}