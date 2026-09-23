package com.example.hospitalappointment.controller;

import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.util.Map;

import org.junit.jupiter.api.Test;

import com.example.hospitalappointment.dto.LoginRequest;
import com.example.hospitalappointment.security.JwtService;

class AuthControllerTest {

    @Test
    void shouldLoginWithValidCredentials() {

        JwtService jwtService =
                mock(JwtService.class);

        AuthController controller =
                new AuthController(jwtService);

        when(jwtService.generateToken("admin"))
                .thenReturn("test-jwt-token");

        LoginRequest request =
                new LoginRequest(
                        "admin",
                        "admin123");

        Map<String, String> response =
                controller.login(request);

        assertNotNull(response);

        assertTrue(response.containsKey("token"));

        assertTrue(
                response.get("token")
                        .equals("test-jwt-token"));
    }

    @Test
    void shouldRejectInvalidCredentials() {

        JwtService jwtService =
                mock(JwtService.class);

        AuthController controller =
                new AuthController(jwtService);

        LoginRequest request =
                new LoginRequest(
                        "wrong",
                        "wrong");

        assertThrows(
                RuntimeException.class,
                () -> controller.login(request));
    }
}