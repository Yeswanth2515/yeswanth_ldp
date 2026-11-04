package yeswanth.assignment;
import java.util.Scanner;
import java.util.regex.Pattern;

public class RegexAssignment {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a sentence: ");
        String sentence = sc.nextLine();

        String regex = "^[A-Z].*\\.$";

        if (Pattern.matches(regex, sentence))
            System.out.println("Valid sentence");
        else
            System.out.println("Invalid sentence");

        sc.close();
    }
}
