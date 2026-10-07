package designpatterns.builder.without_dp;

public class Main {

    public static void main(String[] args) {

        Employee employee = new Employee(
                "Rahul",
                25,
                "rahul@gmail.com",
                "9876543210",
                "IT",
                "Hyderabad",
                60000
        );

        employee.displayEmployee();
    }
}