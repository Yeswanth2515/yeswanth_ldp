package com.example.spring_boot_learning;

import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.access.prepost.PostAuthorize;
import org.springframework.stereotype.Service;

@Service
public class SecurityService {

    @PreAuthorize("hasRole('ADMIN')")
    public String adminOperation() {
        return "Admin operation executed";
    }

    @PreAuthorize("hasRole('USER')")
    public String userOperation() {
        return "User operation executed";
    }

    @PreAuthorize("hasAuthority('ROLE_ADMIN')")
    public String authorityOperation() {
        return "Authority operation executed";
    }

    @PostAuthorize("returnObject == authentication.name")
    public String getCurrentUser(String username) {
        return username;
    }
}