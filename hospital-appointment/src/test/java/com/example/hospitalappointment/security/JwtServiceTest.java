package com.example.hospitalappointment.security;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Base64;

import org.junit.jupiter.api.Test;

import io.jsonwebtoken.Jwts;

class JwtServiceTest {

    private final String testSecret =
            Base64.getEncoder().encodeToString(
                    Jwts.SIG.HS256.key().build().getEncoded());

    private final JwtService jwtService =
            new JwtService(testSecret);

    @Test
    void shouldGenerateToken() {

        String token = jwtService.generateToken("admin");

        assertNotNull(token);
        assertFalse(token.isEmpty());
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
                jwtService.isTokenValid("invalid-token", "admin");

        assertFalse(result);
    }
}