package designpatterns.builder.with_dp;

public class Employee {

    private String name;
    private int age;
    private String email;
    private String phone;
    private String department;
    private String address;
    private double salary;

    private Employee(Builder builder) {

        this.name = builder.name;
        this.age = builder.age;
        this.email = builder.email;
        this.phone = builder.phone;
        this.department = builder.department;
        this.address = builder.address;
        this.salary = builder.salary;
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

    public static class Builder {

        private String name;
        private int age;
        private String email;
        private String phone;
        private String department;
        private String address;
        private double salary;

        public Builder setName(String name) {
            this.name = name;
            return this;
        }

        public Builder setAge(int age) {
            this.age = age;
            return this;
        }

        public Builder setEmail(String email) {
            this.email = email;
            return this;
        }

        public Builder setPhone(String phone) {
            this.phone = phone;
            return this;
        }

        public Builder setDepartment(String department) {
            this.department = department;
            return this;
        }

        public Builder setAddress(String address) {
            this.address = address;
            return this;
        }

        public Builder setSalary(double salary) {
            this.salary = salary;
            return this;
        }

        public Employee build() {
            return new Employee(this);
        }
    }
}