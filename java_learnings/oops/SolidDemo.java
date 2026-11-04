package oops;
// ==========================================
// SOLID PRINCIPLES DEMO
// ==========================================


// ==========================================
// S - SINGLE RESPONSIBILITY PRINCIPLE
// ==========================================

class SalaryCalculator {

    public double calculateSalary(double salary) {

        return salary;
    }
}


class EmployeeRepository {

    public void saveEmployee() {

        System.out.println(
            "Employee saved to database"
        );
    }
}


class ReportGenerator {

    public void generateReport() {

        System.out.println(
            "Employee report generated"
        );
    }
}


// ==========================================
// O - OPEN/CLOSED PRINCIPLE
// ==========================================

interface Payment {

    void pay();
}


class UPIPayment implements Payment {

    @Override
    public void pay() {

        System.out.println(
            "Payment through UPI"
        );
    }
}


class CardPayment implements Payment {

    @Override
    public void pay() {

        System.out.println(
            "Payment through Card"
        );
    }
}


// We can add another payment method
// without modifying existing classes.

class CashPayment implements Payment {

    @Override
    public void pay() {

        System.out.println(
            "Payment through Cash"
        );
    }
}


// ==========================================
// L - LISKOV SUBSTITUTION PRINCIPLE
// ==========================================

class Bird {

    public void eat() {

        System.out.println(
            "Bird is eating"
        );
    }
}


class Sparrow extends Bird {

    public void fly() {

        System.out.println(
            "Sparrow is flying"
        );
    }
}




// ==========================================
// I - INTERFACE SEGREGATION PRINCIPLE
// ==========================================

interface Workable {

    void work();
}


interface Eatable {

    void eat();
}


class Human implements Workable, Eatable {

    @Override
    public void work() {

        System.out.println(
            "Human is working"
        );
    }

    @Override
    public void eat() {

        System.out.println(
            "Human is eating"
        );
    }
}


// Robot only needs to work.
// It is not forced to implement eat().

class Robot implements Workable {

    @Override
    public void work() {

        System.out.println(
            "Robot is working"
        );
    }
}


// ==========================================
// D - DEPENDENCY INVERSION PRINCIPLE
// ==========================================

interface Database {

    void save();
}


class MySQLDatabase implements Database {

    @Override
    public void save() {

        System.out.println(
            "Saving data to MySQL"
        );
    }
}


class PostgreSQLDatabase implements Database {

    @Override
    public void save() {

        System.out.println(
            "Saving data to PostgreSQL"
        );
    }
}


// UserService depends on Database interface,
// not directly on MySQLDatabase.

class UserService {

    private Database database;


    // Dependency is provided from outside.

    UserService(Database database) {

        this.database = database;
    }


    public void saveUser() {

        database.save();
    }
}


// ==========================================
// MAIN CLASS
// ==========================================

public class SolidDemo {

    public static void main(String[] args) {


        // ==================================
        // S - SINGLE RESPONSIBILITY
        // ==================================

        SalaryCalculator salaryCalculator =
                new SalaryCalculator();

        System.out.println(
            "Salary: "
            + salaryCalculator.calculateSalary(50000)
        );


        EmployeeRepository repository =
                new EmployeeRepository();

        repository.saveEmployee();


        ReportGenerator report =
                new ReportGenerator();

        report.generateReport();



        // ==================================
        // O - OPEN/CLOSED
        // ==================================

        Payment upi =
                new UPIPayment();

        Payment card =
                new CardPayment();

        Payment cash =
                new CashPayment();


        upi.pay();

        card.pay();

        cash.pay();



        // ==================================
        // L - LISKOV SUBSTITUTION
        // ==================================

        Bird bird =
                new Sparrow();

        bird.eat();

        Sparrow sparrow =
                new Sparrow();

        sparrow.fly();



        // ==================================
        // I - INTERFACE SEGREGATION
        // ==================================

        Human human =
                new Human();

        human.work();

        human.eat();


        Robot robot =
                new Robot();

        robot.work();



        // ==================================
        // D - DEPENDENCY INVERSION
        // ==================================

        Database mysql =
                new MySQLDatabase();

        UserService mysqlService =
                new UserService(mysql);

        mysqlService.saveUser();


        Database postgresql =
                new PostgreSQLDatabase();

        UserService postgresService =
                new UserService(postgresql);

        postgresService.saveUser();
    }
}