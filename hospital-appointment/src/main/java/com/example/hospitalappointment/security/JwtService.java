package com.example.hospitalappointment.security;

import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.time.temporal.ChronoUnit;

import javax.crypto.SecretKey;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import lombok.extern.slf4j.Slf4j;

@Service
@Slf4j
public class JwtService {

    private final SecretKey key;

    public JwtService(
            @Value("${jwt.secret}") String secretKey) {

        this.key = Keys.hmacShaKeyFor(
                secretKey.getBytes(StandardCharsets.UTF_8));
    }

    public String generateToken(String username) {

        log.info("Generating JWT for username: {}",
                username);

        Instant now = Instant.now();

        Instant expirationTime =
                now.plus(1, ChronoUnit.HOURS);

        String token = Jwts.builder()
                .subject(username)
                .claim("iat", now.getEpochSecond())
                .claim("exp", expirationTime.getEpochSecond())
                .signWith(key)
                .compact();

        log.info("JWT generated successfully for username: {}",
                username);

        return token;
    }

    public String extractUsername(String token) {

        String username = Jwts.parser()
                .verifyWith(key)
                .build()
                .parseSignedClaims(token)
                .getPayload()
                .getSubject();

        log.debug("Username extracted from JWT: {}",
                username);

        return username;
    }

    public boolean isTokenValid(
            String token,
            String username) {

        try {
            String extractedUsername =
                    extractUsername(token);

            boolean valid =
                    extractedUsername.equals(username);

            if (valid) {
                log.debug(
                        "JWT validation successful for username: {}",
                        username);
            } else {
                log.warn(
                        "JWT username mismatch for username: {}",
                        username);
            }

            return valid;

        } catch (Exception exception) {

            log.warn(
                    "JWT validation failed for username: {}",
                    username);

            return false;
        }
    }
}