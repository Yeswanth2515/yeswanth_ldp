class SalaryCalculator {
    double calculateSalary(double basic, double allowance) {
        return basic + allowance;
    }
}

class PayrollRepository {
    void savePayroll(double salary) {
        System.out.println("Saving salary to database: " + salary);
    }
}

public class Solution {
    public static void main(String[] args) {
        SalaryCalculator calculator = new SalaryCalculator();
        PayrollRepository repository = new PayrollRepository();

        double salary = calculator.calculateSalary(30000, 5000);
        repository.savePayroll(salary);
    }
}