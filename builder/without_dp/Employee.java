package designpatterns.builder.without_dp;

public class Employee {

    private String name;
    private int age;
    private String email;
    private String phone;
    private String department;
    private String address;
    private double salary;

    public Employee(
            String name,
            int age,
            String email,
            String phone,
            String department,
            String address,
            double salary) {

        this.name = name;
        this.age = age;
        this.email = email;
        this.phone = phone;
        this.department = department;
        this.address = address;
        this.salary = salary;
    }

    public void displayEmployee() {

        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("Email: " + email);
        System.out.println("Phone: " + phone);
        System.out.println("Department: " + department);
        System.out.println("Address: " + address);
        System.out.println("Salary: " + salary);
    }
}