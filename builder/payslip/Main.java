package designpatterns.builder.payslip;

public class Main {

    public static void main(String[] args) {

        Payslip payslip = new Payslip.Builder()
                .setEmployeeId("EMP101")
                .setEmployeeName("Rahul")
                .setDesignation("Software Engineer")
                .setBasic(50000)
                .setHra(15000)
                .setDa(10000)
                .setBonus(5000)
                .setAllowance(3000)
                .setPf(6000)
                .setTax(5000)
                .build();

        payslip.displayPayslip();
    }
}