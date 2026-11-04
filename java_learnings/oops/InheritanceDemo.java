package oops;
// ==========================================
// Parent / Base Class
// ==========================================

class Person {

    protected String name;

    Person(String name) {

        this.name = name;

        System.out.println(
            "Person constructor called"
        );
    }

    void displayName() {

        System.out.println(
            "Name: " + name
        );
    }
}


// ==========================================
// SINGLE INHERITANCE
// ==========================================

class Employee extends Person {

    private double salary;

    Employee(
        String name,
        double salary
    ) {

        // Calling Person constructor
        super(name);

        this.salary = salary;

        System.out.println(
            "Employee constructor called"
        );
    }


    public double getSalary() {

        return salary;
    }


    void work() {

        System.out.println(
            name + " is working"
        );
    }
}


// ==========================================
// MULTILEVEL INHERITANCE
// ==========================================

class Developer extends Employee {

    private String programmingLanguage;

    Developer(
        String name,
        double salary,
        String programmingLanguage
    ) {

        // Calling Employee constructor
        super(name, salary);

        this.programmingLanguage =
                programmingLanguage;

        System.out.println(
            "Developer constructor called"
        );
    }


    void writeCode() {

        System.out.println(
            name
            + " is coding in "
            + programmingLanguage
        );
    }


    void displayDeveloperDetails() {

        // inherited from Person
        System.out.println(
            "Name: " + name
        );

        // salary is private in Employee,
        // so access it using getter
        System.out.println(
            "Salary: " + getSalary()
        );

        System.out.println(
            "Language: "
            + programmingLanguage
        );
    }
}


// ==========================================
// HIERARCHICAL INHERITANCE
// ==========================================

class Tester extends Employee {

    private String testingTool;

    Tester(
        String name,
        double salary,
        String testingTool
    ) {

        // Calling Employee constructor
        super(name, salary);

        this.testingTool = testingTool;

        System.out.println(
            "Tester constructor called"
        );
    }


    void testSoftware() {

        System.out.println(
            name
            + " is testing using "
            + testingTool
        );
    }


    void displayTesterDetails() {

        System.out.println(
            "Name: " + name
        );

        System.out.println(
            "Salary: " + getSalary()
        );

        System.out.println(
            "Testing Tool: "
            + testingTool
        );
    }
}


// ==========================================
// Main Class
// ==========================================

public class InheritanceDemo {

    public static void main(String[] args) {



        System.out.println(
            "----- Developer -----"
        );

        Developer developer =
            new Developer(
                "Yeswanth",
                50000,
                "Java"
            );

        System.out.println();


        // Method inherited from Person
        developer.displayName();


        // Method inherited from Employee
        developer.work();


        // Developer's own method
        developer.writeCode();


        developer.displayDeveloperDetails();





        System.out.println(
            "\n----- Tester -----"
        );

        Tester tester =
            new Tester(
                "Rahul",
                45000,
                "Selenium"
            );

        System.out.println();


        // inherited from Person
        tester.displayName();


        // inherited from Employee
        tester.work();


        // Tester's own method
        tester.testSoftware();


        tester.displayTesterDetails();


        System.out.println(
            "\n----- Employee -----"
        );

        Employee employee =
            new Employee(
                "Priya",
                40000
            );

        employee.displayName();

        employee.work();

        System.out.println(
            "Salary: "
            + employee.getSalary()
        );
    }
}