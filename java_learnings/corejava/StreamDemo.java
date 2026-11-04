package corejava;

import java.util.*;
import java.util.stream.*;

class Employee {
    String name;
    String department;
    int salary;
    int age;

    Employee(String name, String department, int salary, int age) {
        this.name = name;
        this.department = department;
        this.salary = salary;
        this.age = age;
    }

    public String toString() {
        return name + " - " + department + " - " + salary + " - " + age;
    }
}

public class StreamDemo {

    public static void main(String[] args) {

        List<Employee> employees = Arrays.asList(
            new Employee("Ravi", "IT", 70000, 25),
            new Employee("Anil", "HR", 50000, 30),
            new Employee("Priya", "IT", 90000, 28),
            new Employee("Sita", "Finance", 60000, 35),
            new Employee("Kiran", "IT", 80000, 32),
            new Employee("Rahul", "HR", 45000, 24)
        );

        // 1. forEach()
        employees.stream()
                .forEach(e -> System.out.println(e.name));

        // 2. filter()
        employees.stream()
                .filter(e -> e.salary > 60000)
                .forEach(e -> System.out.println(e));

        // 3. map()
        employees.stream()
                .map(e -> e.name.toUpperCase())
                .forEach(System.out::println);

        // 4. sorted()
        employees.stream()
                .sorted(Comparator.comparing(e -> e.salary))
                .forEach(System.out::println);

        // 5. sorted() descending
        employees.stream()
                .sorted(Comparator.comparing((Employee e) -> e.salary).reversed())
                .forEach(System.out::println);

        // 6. limit()
        employees.stream()
                .limit(3)
                .forEach(System.out::println);

        // 7. skip()
        employees.stream()
                .skip(2)
                .forEach(System.out::println);

        // 8. count()
        long count = employees.stream()
                .filter(e -> e.department.equals("IT"))
                .count();

        System.out.println("IT employees: " + count);

        // 9. min()
        Employee min = employees.stream()
                .min(Comparator.comparing(e -> e.salary))
                .orElse(null);

        System.out.println("Lowest salary: " + min);

        // 10. max()
        Employee max = employees.stream()
                .max(Comparator.comparing(e -> e.salary))
                .orElse(null);

        System.out.println("Highest salary: " + max);

        // 11. anyMatch()
        boolean any = employees.stream()
                .anyMatch(e -> e.salary > 85000);

        System.out.println("Salary above 85000: " + any);

        // 12. allMatch()
        boolean all = employees.stream()
                .allMatch(e -> e.age >= 18);

        System.out.println("All adults: " + all);

        // 13. noneMatch()
        boolean none = employees.stream()
                .noneMatch(e -> e.salary < 30000);

        System.out.println("Nobody below 30000: " + none);

        // 14. findFirst()
        Employee first = employees.stream()
                .findFirst()
                .orElse(null);

        System.out.println("First employee: " + first);

        // 15. collect()
        List<Employee> highSalary = employees.stream()
                .filter(e -> e.salary > 60000)
                .collect(Collectors.toList());

        System.out.println("High salary employees: " + highSalary);

        // 16. mapToInt() + sum()
        int totalSalary = employees.stream()
                .mapToInt(e -> e.salary)
                .sum();

        System.out.println("Total salary: " + totalSalary);

        // 17. average()
        double averageSalary = employees.stream()
                .mapToInt(e -> e.salary)
                .average()
                .orElse(0);

        System.out.println("Average salary: " + averageSalary);

        // 18. reduce()
        int reducedSalary = employees.stream()
                .map(e -> e.salary)
                .reduce(0, (a, b) -> a + b);

        System.out.println("Reduce total: " + reducedSalary);

        // 19. distinct()
        employees.stream()
                .map(e -> e.department)
                .distinct()
                .forEach(System.out::println);
    }
}
