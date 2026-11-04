package com.example.spring_boot_learning;

import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;

public class PasswordGenerator {

    public static void main(String[] args) {

        BCryptPasswordEncoder encoder =
                new BCryptPasswordEncoder();

        System.out.println("Admin password:");
        System.out.println(encoder.encode("admin123"));

        System.out.println();

        System.out.println("User password:");
        System.out.println(encoder.encode("user123"));
    }
}