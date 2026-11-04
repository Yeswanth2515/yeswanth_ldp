package yeswanth.assignment.streamassignment;

import java.util.*;
import java.util.stream.Collectors;

public class StudentService {

    // 1. Names of all departments
    public void printDepartments(List<Student> students) {

        List<Integer> result=students.stream()
                .map(Student::getId)
                .distinct()
                .toList();
        System.out.println(result);
    }



    // 2. Students enrolled after 2018
    public void enrolledAfter2018(List<Student> students) {

        students.stream()
                .filter(s -> s.getEnrollmentYear() > 2018)
                .forEach(System.out::println);
    }


    // 3. Male students in Computer Science
    public void maleComputerScience(List<Student> students) {

        students.stream()
                .filter(s -> s.getGender().equals("Male"))
                .filter(s -> s.getDepartment().equals("Computer Science"))
                .forEach(System.out::println);
    }


    // 4. Number of male and female students
    public void countByGender(List<Student> students) {

        Map<String, Long> result =
                students.stream()
                        .collect(Collectors.groupingBy(
                                Student::getGender,
                                Collectors.counting()
                        ));

        System.out.println(result);
    }


    // 5. Average age of male and female students
    public void averageAgeByGender(List<Student> students) {

        Map<String, Double> result =
                students.stream()
                        .collect(Collectors.groupingBy(
                                Student::getGender,
                                Collectors.averagingInt(Student::getAge)
                        ));

        System.out.println(result);
    }


    // 6. Student with highest percentage
    public void highestPercentage(List<Student> students) {

        students.stream()
                .max(Comparator.comparingDouble(Student::getPercentage))
                .ifPresent(System.out::println);
    }


    // 7. Number of students in each department
    public void countByDepartment(List<Student> students) {

        Map<String, Long> result =
                students.stream()
                        .collect(Collectors.groupingBy(
                                Student::getDepartment,
                                Collectors.counting()
                        ));

        System.out.println(result);
    }


    // 8. Average percentage in each department
    public void averagePercentageByDepartment(
            List<Student> students) {

        Map<String, Double> result =
                students.stream()
                        .collect(Collectors.groupingBy(
                                Student::getDepartment,
                                Collectors.averagingDouble(
                                        Student::getPercentage)
                        ));

        System.out.println(result);
    }


    // 9. Youngest male student in Electronic
    public void youngestMaleElectronic(
            List<Student> students) {

        students.stream()
                .filter(s -> s.getGender().equals("Male"))
                .filter(s -> s.getDepartment().equals("Electronic"))
                .min(Comparator.comparingInt(Student::getAge))
                .ifPresent(System.out::println);
    }


    // 10. Male and female students in Computer Science
    public void countGenderInComputerScience(
            List<Student> students) {

        Map<String, Long> result =
                students.stream()
                        .filter(s ->
                                s.getDepartment()
                                 .equals("Computer Science"))
                        .collect(Collectors.groupingBy(
                                Student::getGender,
                                Collectors.counting()
                        ));

        System.out.println(result);
    }
}
