package oops;
// ==========================================
// Parent Class
// ==========================================

class Employee {

    protected String name;

    Employee(String name) {

        this.name = name;
    }


    void work() {

        System.out.println(
            name + " is doing employee work"
        );
    }
}


// ==========================================
// Developer
// Runtime Polymorphism through Overriding
// ==========================================

class Developer extends Employee {

    Developer(String name) {

        super(name);
    }


    @Override
    void work() {

        System.out.println(
            name + " is writing code"
        );
    }


    void writeCode() {

        System.out.println(
            name + " is developing software"
        );
    }
}


// ==========================================
// Tester
// ==========================================

class Tester extends Employee {

    Tester(String name) {

        super(name);
    }


    @Override
    void work() {

        System.out.println(
            name + " is testing software"
        );
    }
}


// ==========================================
// Manager
// ==========================================

class Manager extends Employee {

    Manager(String name) {

        super(name);
    }


    @Override
    void work() {

        System.out.println(
            name + " is managing the team"
        );
    }
}


// ==========================================
// Compile-Time Polymorphism
// Method Overloading
// ==========================================

class Calculator {

    int add(int a, int b) {

        return a + b;
    }


    int add(
        int a,
        int b,
        int c
    ) {

        return a + b + c;
    }


    double add(
        double a,
        double b
    ) {

        return a + b;
    }
}


// ==========================================
// Main Class
// ==========================================

public class PolymorphismDemo {

    public static void main(String[] args) {


        // ==================================
        // COMPILE-TIME POLYMORPHISM
        // Method Overloading
        // ==================================

        System.out.println(
            "----- Compile-Time Polymorphism -----"
        );

        Calculator calculator =
                new Calculator();

        System.out.println(
            calculator.add(10, 20)
        );

        System.out.println(
            calculator.add(10, 20, 30)
        );

        System.out.println(
            calculator.add(10.5, 20.5)
        );


        // ==================================
        // RUNTIME POLYMORPHISM
        // Parent Reference → Child Object
        // ==================================

        System.out.println(
            "\n----- Runtime Polymorphism -----"
        );


        Employee employee1 =
                new Developer("Yeswanth");

        Employee employee2 =
                new Tester("Rahul");

        Employee employee3 =
                new Manager("Priya");


        employee1.work();

        employee2.work();

        employee3.work();


        // ==================================
        // POLYMORPHIC ARRAY
        // ==================================

        System.out.println(
            "\n----- Polymorphic Array -----"
        );


        Employee[] employees = {

            new Developer("Arun"),

            new Tester("Kiran"),

            new Manager("Ravi")
        };


        for (Employee employee : employees) {

            employee.work();
        }


        // ==================================
        // UPCASTING
        // ==================================

        System.out.println(
            "\n----- Upcasting -----"
        );


        Employee employee =
                new Developer("John");

        employee.work();


        // ==================================
        // DOWNCASTING
        // ==================================

        System.out.println(
            "\n----- Downcasting -----"
        );


        if (employee instanceof Developer) {

            Developer developer =
                    (Developer) employee;

            developer.writeCode();
        }
    }
}