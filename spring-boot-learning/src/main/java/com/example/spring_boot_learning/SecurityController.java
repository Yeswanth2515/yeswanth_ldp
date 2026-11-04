package com.example.spring_boot_learning;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class SecurityController {

    private final SecurityService securityService;

    public SecurityController(SecurityService securityService) {
        this.securityService = securityService;
    }

    @GetMapping("/method/admin")
    public String admin() {
        return securityService.adminOperation();
    }

    @GetMapping("/method/user")
    public String user() {
        return securityService.userOperation();
    }

    @GetMapping("/method/authority")
    public String authority() {
        return securityService.authorityOperation();
    }

    @GetMapping("/method/profile")
    public String profile(@RequestParam String username) {
        return securityService.getCurrentUser(username);
    }
}