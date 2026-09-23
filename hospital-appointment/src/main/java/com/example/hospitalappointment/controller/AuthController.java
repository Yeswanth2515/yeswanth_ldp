package com.example.hospitalappointment.controller;

import java.util.Map;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.example.hospitalappointment.exception.InvalidCredentialsException;
import com.example.hospitalappointment.dto.LoginRequest;
import com.example.hospitalappointment.security.JwtService;

@RestController
@RequestMapping("/auth")
public class AuthController {

    private final JwtService jwtService;

    public AuthController(JwtService jwtService) {
        this.jwtService = jwtService;
    }

    @PostMapping("/login")
    public Map<String, String> login(
            @RequestBody LoginRequest request) {

        if (!"admin".equals(request.getUsername())
                || !"admin123".equals(request.getPassword())) {

            throw new InvalidCredentialsException(
                    "Invalid username or password");
        }

        String token = jwtService.generateToken(
                request.getUsername());

        return Map.of("token", token);
    }
}