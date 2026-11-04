class Payroll {
    double calculateSalary(double basic, double allowance) {
        return basic + allowance;
    }

    void savePayroll(double salary) {
        System.out.println("Saving salary to database: " + salary);
    }
}

public class Violation {
    public static void main(String[] args) {
        Payroll payroll = new Payroll();

        double salary = payroll.calculateSalary(30000, 5000);
        payroll.savePayroll(salary);
    }
}