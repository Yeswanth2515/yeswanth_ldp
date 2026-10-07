package com.example.hospitalappointment.security;

import java.io.IOException;

import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;


import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import lombok.extern.slf4j.Slf4j;

@Component
@Slf4j
public class JwtAuthenticationFilter extends OncePerRequestFilter {

    private final JwtService jwtService;

    public JwtAuthenticationFilter(JwtService jwtService) {
        this.jwtService = jwtService;
    }

    @Override
    protected void doFilterInternal(
            HttpServletRequest request,
            HttpServletResponse response,
            FilterChain filterChain)
            throws ServletException, IOException {

        String authorizationHeader =
                request.getHeader("Authorization");

        if (authorizationHeader == null
                || !authorizationHeader.startsWith("Bearer ")) {

            log.debug(
                    "No Bearer token found for request: {} {}",
                    request.getMethod(),
                    request.getRequestURI());

            filterChain.doFilter(request, response);
            return;
        }

        String token = authorizationHeader.substring(7);

        String username;

        try {
            username = jwtService.extractUsername(token);

            log.debug(
                    "JWT username extracted successfully: {}",
                    username);

        } catch (Exception exception) {

            log.warn(
                    "Invalid JWT received for request: {} {}",
                    request.getMethod(),
                    request.getRequestURI());

            filterChain.doFilter(request, response);
            return;
        }

        if (SecurityContextHolder.getContext()
                .getAuthentication() == null) {

            UserDetails userDetails = User
                    .withUsername(username)
                    .password("")
                    .roles("ADMIN")
                    .build();

            if (jwtService.isTokenValid(
                    token,
                    userDetails.getUsername())) {

                UsernamePasswordAuthenticationToken authentication =
                        new UsernamePasswordAuthenticationToken(
                                userDetails,
                                null,
                                userDetails.getAuthorities());

                SecurityContextHolder
                        .getContext()
                        .setAuthentication(authentication);

                log.info(
                        "JWT authentication successful for username: {}",
                        username);

            } else {

                log.warn(
                        "JWT validation failed for username: {}",
                        username);
            }
        }

        filterChain.doFilter(request, response);
    }
}