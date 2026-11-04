package designpatterns.builder.with_dp;

public class Main {

    public static void main(String[] args) {

        Employee employee = new Employee.Builder()
                .setName("Rahul")
                .setAge(25)
                .setEmail("rahul@gmail.com")
                .setPhone("9876543210")
                .setDepartment("IT")
                .setAddress("Hyderabad")
                .build();

        employee.displayEmployee();
    }
}