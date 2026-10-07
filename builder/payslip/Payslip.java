package designpatterns.builder.payslip;

public class Payslip {

    private String employeeId;
    private String employeeName;
    private String designation;

    private double basic;
    private double hra;
    private double da;
    private double bonus;
    private double allowance;

    private double pf;
    private double tax;

    private Payslip(Builder builder) {
        this.employeeId = builder.employeeId;
        this.employeeName = builder.employeeName;
        this.designation = builder.designation;

        this.basic = builder.basic;
        this.hra = builder.hra;
        this.da = builder.da;
        this.bonus = builder.bonus;
        this.allowance = builder.allowance;

        this.pf = builder.pf;
        this.tax = builder.tax;
    }

    public void displayPayslip() {

        double totalEarnings =
                basic + hra + da + bonus + allowance;

        double totalDeductions =
                pf + tax;

        double netSalary =
                totalEarnings - totalDeductions;

        System.out.println("----- PAYSLIP -----");
        System.out.println("Employee ID : " + employeeId);
        System.out.println("Employee Name : " + employeeName);
        System.out.println("Designation : " + designation);

        System.out.println("\nEARNINGS");
        System.out.println("Basic      : " + basic);
        System.out.println("HRA        : " + hra);
        System.out.println("DA         : " + da);
        System.out.println("Bonus      : " + bonus);
        System.out.println("Allowance  : " + allowance);

        System.out.println("\nDEDUCTIONS");
        System.out.println("PF         : " + pf);
        System.out.println("Tax        : " + tax);

        System.out.println("\nTotal Earnings   : " + totalEarnings);
        System.out.println("Total Deductions : " + totalDeductions);
        System.out.println("Net Salary       : " + netSalary);
    }

    public static class Builder {

        private String employeeId;
        private String employeeName;
        private String designation;

        private double basic;
        private double hra;
        private double da;
        private double bonus;
        private double allowance;

        private double pf;
        private double tax;

        public Builder setEmployeeId(String employeeId) {
            this.employeeId = employeeId;
            return this;
        }

        public Builder setEmployeeName(String employeeName) {
            this.employeeName = employeeName;
            return this;
        }

        public Builder setDesignation(String designation) {
            this.designation = designation;
            return this;
        }

        public Builder setBasic(double basic) {
            this.basic = basic;
            return this;
        }

        public Builder setHra(double hra) {
            this.hra = hra;
            return this;
        }

        public Builder setDa(double da) {
            this.da = da;
            return this;
        }

        public Builder setBonus(double bonus) {
            this.bonus = bonus;
            return this;
        }

        public Builder setAllowance(double allowance) {
            this.allowance = allowance;
            return this;
        }

        public Builder setPf(double pf) {
            this.pf = pf;
            return this;
        }

        public Builder setTax(double tax) {
            this.tax = tax;
            return this;
        }

        public Payslip build() {
            return new Payslip(this);
        }
    }
}