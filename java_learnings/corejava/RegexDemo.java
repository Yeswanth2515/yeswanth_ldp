package corejava;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class RegexDemo {

    public static void main(String[] args) {

        // 1. Digits validation

        String number = "12345";

        System.out.println(
            "5 digits: "
            + number.matches("\\d{5}")
        );


        // 2. Phone validation

        String phone = "9876543210";

        boolean validPhone =
            phone.matches("[6-9]\\d{9}");

        System.out.println(
            "Valid phone: " + validPhone
        );


        // 3. Email validation

        String email =
            "yeswanth@gmail.com";

        boolean validEmail = email.matches(
            "^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$"
        );

        System.out.println(
            "Valid email: " + validEmail
        );


        // 4. Password validation

        String password = "Java1234";

        boolean validPassword =
            password.matches(".{8,}");

        System.out.println(
            "Valid password: " + validPassword
        );


        // 5. Remove numbers

        String text =
            "Java123Python456";

        String withoutNumbers =
            text.replaceAll("\\d", "");

        System.out.println(
            "Without numbers: "
            + withoutNumbers
        );


        // 6. Keep only numbers

        String onlyNumbers =
            text.replaceAll("\\D", "");

        System.out.println(
            "Only numbers: "
            + onlyNumbers
        );


        // 7. Pattern and Matcher

        String message =
            "Contact me at 9876543210";

        Pattern pattern =
            Pattern.compile("\\d{10}");

        Matcher matcher =
            pattern.matcher(message);

        if (matcher.find()) {

            System.out.println(
                "Found: " + matcher.group()
            );
        }
    }
}