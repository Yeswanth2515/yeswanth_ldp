package yeswanth.assignment;
import java.nio.file.*;
import java.util.Scanner;
import java.util.regex.Pattern;
import java.util.regex.PatternSyntaxException;

public class FileRegexSearch {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        Path home = Paths.get(
            "C:\\Users\\yeswa\\OneDrive\\Desktop\\java_learnings"
        );

        while (true) {

            System.out.print("Enter regex (or exit): ");
            String regex = sc.nextLine();

            if (regex.equalsIgnoreCase("exit"))
                break;

            try {

                Pattern pattern = Pattern.compile(regex);

                try (var files = Files.walk(home)) {

                    files.filter(Files::isRegularFile)
                         .filter(p -> pattern.matcher(
                             p.getFileName().toString()
                         ).matches())
                         .forEach(p -> System.out.println(
                             p.toAbsolutePath()
                         ));
                }

            } catch (PatternSyntaxException e) {

                System.out.println(
                    "Invalid regular expression."
                );

            } catch (Exception e) {

                System.out.println(
                    "Error: " + e.getMessage()
                );
            }
        }

        sc.close();
    }
}