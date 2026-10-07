package com.example.hospitalappointment.controller;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.util.Map;

import org.junit.jupiter.api.Test;

import com.example.hospitalappointment.dto.LoginRequest;
import com.example.hospitalappointment.security.JwtService;

class AuthControllerTest {

    @Test
    void shouldLoginSuccessfully() {

        JwtService jwtService = mock(JwtService.class);

        when(jwtService.generateToken("admin"))
                .thenReturn("test-jwt-token");

        AuthController authController =
                new AuthController(jwtService);

        LoginRequest request =
                new LoginRequest("admin", "admin123");

        Map<String, String> response =
                authController.login(request);

        assertNotNull(response);

        assertTrue(response.containsKey("token"));

        assertEquals(
                "test-jwt-token",
                response.get("token"));
    }

    @Test
    void shouldRejectInvalidCredentials() {

        JwtService jwtService =
                mock(JwtService.class);

        AuthController authController =
                new AuthController(jwtService);

        LoginRequest request =
                new LoginRequest("wrong", "wrong");

        try {
            authController.login(request);
        } catch (RuntimeException exception) {
            assertEquals(
                    "Invalid username or password",
                    exception.getMessage());
        }
    }
}