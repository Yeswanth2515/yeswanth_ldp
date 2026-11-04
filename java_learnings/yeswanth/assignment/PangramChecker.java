package yeswanth.assignment;
import java.util.Scanner;

public class PangramChecker {

    static boolean isPangram(String str) {

        boolean[] letters = new boolean[26];

        for (char ch : str.toLowerCase().toCharArray()) {

            if (ch >= 'a' && ch <= 'z')
                letters[ch - 'a'] = true;
        }

        for (boolean present : letters) {

            if (!present)
                return false;
        }

        return true;
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a string: ");
        String str = sc.nextLine();

        System.out.println(
            isPangram(str)
                ? "Contains all letters a-z"
                : "Does not contain all letters a-z"
        );

        sc.close();
    }
}

/*
Time Complexity: O(n)
Space Complexity: O(1)
*/