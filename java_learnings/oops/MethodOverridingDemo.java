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


    void attendMeeting() {

        System.out.println(
            name + " is attending a meeting"
        );
    }
}


// ==========================================
// Developer
//
// Overrides work()
// ==========================================

class Developer extends Employee {

    Developer(String name) {

        super(name);
    }


    @Override
    void work() {

        System.out.println(
            name + " is writing Java code"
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
//
// Overrides work()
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


    void testApplication() {

        System.out.println(
            name + " is testing the application"
        );
    }
}


// ==========================================
// Manager
//
// Overrides work()
// and also calls parent version
// ==========================================

class Manager extends Employee {

    Manager(String name) {

        super(name);
    }


    @Override
    void work() {

        // Calling parent method
        super.work();

        System.out.println(
            name + " is managing the team"
        );
    }
}


// ==========================================
// Main Class
// ==========================================

public class MethodOverridingDemo {

    public static void main(String[] args) {


        // ==================================
        // Parent object
        // ==================================

        System.out.println(
            "----- Employee -----"
        );

        Employee employee =
            new Employee("Ravi");

        employee.work();

        employee.attendMeeting();



        // ==================================
        // Developer overrides work()
        // ==================================

        System.out.println(
            "\n----- Developer -----"
        );

        Developer developer =
            new Developer("Yeswanth");

        developer.work();

        developer.attendMeeting();

        developer.writeCode();



        // ==================================
        // Tester overrides work()
        // ==================================

        System.out.println(
            "\n----- Tester -----"
        );

        Tester tester =
            new Tester("Rahul");

        tester.work();

        tester.attendMeeting();

        tester.testApplication();



        // ==================================
        // Manager uses super.work()
        // ==================================

        System.out.println(
            "\n----- Manager -----"
        );

        Manager manager =
            new Manager("Priya");

        manager.work();
    }
}