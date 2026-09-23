package com.example.hospitalappointment.security;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class JwtServiceTest {

    private final JwtService jwtService = new JwtService();

    @Test
    void shouldGenerateToken() {

        String token = jwtService.generateToken("admin");

        assertTrue(token != null);
        assertTrue(!token.isEmpty());
    }

    @Test
    void shouldExtractUsernameFromToken() {

        String token = jwtService.generateToken("admin");

        String username =
                jwtService.extractUsername(token);

        assertEquals("admin", username);
    }

    @Test
    void shouldReturnTrueForValidTokenAndUsername() {

        String token = jwtService.generateToken("admin");

        boolean result =
                jwtService.isTokenValid(token, "admin");

        assertTrue(result);
    }

    @Test
    void shouldReturnFalseForDifferentUsername() {

        String token = jwtService.generateToken("admin");

        boolean result =
                jwtService.isTokenValid(token, "user");

        assertFalse(result);
    }

    @Test
    void shouldReturnFalseForInvalidToken() {

        boolean result =
                jwtService.isTokenValid(
                        "invalid-token",
                        "admin");

        assertFalse(result);
    }
}