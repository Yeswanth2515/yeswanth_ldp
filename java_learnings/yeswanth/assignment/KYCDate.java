package yeswanth.assignment;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.Scanner;

public class KYCDate {

    static DateTimeFormatter f =
            DateTimeFormatter.ofPattern("dd-MM-yyyy");

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        while (n-- > 0) {

            LocalDate signup = LocalDate.parse(sc.next(), f);
            LocalDate today = LocalDate.parse(sc.next(), f);

            LocalDate anniversary = LocalDate.of(
                    today.getYear(),
                    signup.getMonth(),
                    signup.getDayOfMonth());

            LocalDate start = anniversary.minusDays(30);

            if (today.isBefore(start))
                System.out.println("No range");
            else {
                LocalDate end = today.isAfter(anniversary)
                        ? anniversary : today;

                System.out.println(
                        start.format(f) + " " + end.format(f));
            }
        }

        sc.close();
    }
}