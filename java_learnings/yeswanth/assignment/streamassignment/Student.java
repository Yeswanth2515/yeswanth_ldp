package yeswanth.assignment.streamassignment;
public class Student {

    private int id;
    private String name;
    private int age;
    private String gender;
    private String department;
    private int enrollmentYear;
    private double percentage;

    public Student(int id, String name, int age, String gender,
                   String department, int enrollmentYear,
                   double percentage) {

        this.id = id;
        this.name = name;
        this.age = age;
        this.gender = gender;
        this.department = department;
        this.enrollmentYear = enrollmentYear;
        this.percentage = percentage;
    }

    public int getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public int getAge() {
        return age;
    }

    public String getGender() {
        return gender;
    }

    public String getDepartment() {
        return department;
    }

    public int getEnrollmentYear() {
        return enrollmentYear;
    }

    public double getPercentage() {
        return percentage;
    }

    @Override
    public String toString() {
        return id + " " + name + " " + age + " " +
               gender + " " + department + " " +
               enrollmentYear + " " + percentage;
    }
}
