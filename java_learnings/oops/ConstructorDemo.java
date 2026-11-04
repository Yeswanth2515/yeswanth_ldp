package oops;
class Employee {

    String name;
    int employeeId;
    double salary;


    // ==================================
    // No-argument constructor
    // ==================================

    Employee() {

        this("Unknown", 0, 0);

        System.out.println(
            "No-argument constructor called"
        );
    }


    // ==================================
    // Constructor with one parameter
    // ==================================

    Employee(String name) {

        this(name, 0, 0);
        System.out.println("Constructor with one parameter");
    }


    // ==================================
    // Parameterized constructor
    // ==================================

    Employee(
        String name,
        int employeeId,
        double salary
    ) {

        this.name = name;
        this.employeeId = employeeId;
        this.salary = salary;
    }


    // ==================================
    // Instance method
    // ==================================

    void displayDetails() {

        System.out.println(
            "Name: " + name
        );

        System.out.println(
            "ID: " + employeeId
        );

        System.out.println(
            "Salary: " + salary
        );

        System.out.println();
    }
}


public class ConstructorDemo {

    public static void main(String[] args) {


        // No-argument constructor

        Employee employee1 =
            new Employee();

        employee1.displayDetails();


        // One-parameter constructor

        Employee employee2 =
            new Employee("Yeswanth");

        employee2.displayDetails();


        // Parameterized constructor

        Employee employee3 =
            new Employee(
                "Rahul",
                102,
                50000
            );

        employee3.displayDetails();
    }
}