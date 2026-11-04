package yeswanth.assignment;
import java.util.*;

public class VampireNumbers {

    static boolean isVampire(int x, int y) {

        if (x % 10 == 0 && y % 10 == 0)
            return false;

        String digits =
                String.valueOf(x) + String.valueOf(y);

        char[] factDigits = digits.toCharArray();
        char[] vampireDigits =
                String.valueOf(x * y).toCharArray();

        Arrays.sort(factDigits);
        Arrays.sort(vampireDigits);

        return Arrays.equals(factDigits, vampireDigits);
    }


    public static void main(String[] args) {

        List<Integer> vampires = new ArrayList<>();

        for (int x = 10; x <= 99; x++) {
            for (int y = x; y <= 99; y++) {

                if (isVampire(x, y))
                    vampires.add(x * y);
            }
        }

        for (int x = 100; x <= 999; x++) {
            for (int y = x; y <= 999; y++) {

                if (isVampire(x, y))
                    vampires.add(x * y);
            }
        }

        Collections.sort(vampires);

        for (int i = 0; i < 100; i++)
            System.out.println(vampires.get(i));
    }
}