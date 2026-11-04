package com.example.telugumovie;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

public class CalculatorTest {

    private int number;

    @BeforeAll
    static void beforeAll() {
        System.out.println("BeforeAll - Starting test class");
    }

    @BeforeEach
    void setUp() {
        number = 10;
        System.out.println("BeforeEach - Setting up");
    }

    @AfterEach
    void tearDown() {
        System.out.println("AfterEach - Cleaning up");
    }

    @AfterAll
    static void afterAll() {
        System.out.println("AfterAll - Finished test class");
    }

    @Test
    @DisplayName("Should correctly add two numbers")
    void shouldAddNumbers() {

        int result = number + 20;

        assertEquals(30, result);
    }

    @Test
    void shouldCheckPositiveNumber() {

        assertTrue(number > 0);
    }

    @Test
    @Disabled("Demonstrating @Disabled")
    void shouldCheckNegativeNumber() {

        assertFalse(number < 0);
    }

    @Test
    void shouldCheckNotNull() {

        String name = "Baahubali";

        assertNotNull(name);
    }

    @Test
    void shouldThrowException() {

        assertThrows(
            RuntimeException.class,
            () -> {
                throw new RuntimeException("Something went wrong");
            }
        );
    }
}