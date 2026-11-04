package corejava;

class Student {

    // Instance variables
    String name;
    int age;
    String department;


    // Instance method
    void displayDetails() {

        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("Department: " + department);
    }


    // Instance method with parameter
    void study(String subject) {

        System.out.println(name + " is studying " + subject);
    }
}


public class ClassesAndObjectsDemo {

    public static void main(String[] args) {

        // Creating first object
        Student student1 = new Student();

        student1.name = "Yeswanth";
        student1.age = 22;
        student1.department = "Computer Science";


        // Creating second object
        Student student2 = new Student();

        student2.name = "Rahul";
        student2.age = 21;
        student2.department = "Information Technology";


        // Accessing first object
        System.out.println("--- Student 1 ---");

        student1.displayDetails();

        student1.study("Java");


        // Accessing second object
        System.out.println("\n--- Student 2 ---");

        student2.displayDetails();

        student2.study("Python");
    }
}