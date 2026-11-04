package com.example.spring_boot_learning;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HelloController {

    @GetMapping("/public")
    public String publicEndpoint() {
        return "Anyone can access this!";
    }

    @GetMapping("/hello")
    public String hello() {
        return "You are authenticated!";
    }

    @GetMapping("/user")
    public String user() {
        return "Welcome User!";
    }

    @GetMapping("/admin")
    public String admin() {
        return "Welcome Admin!";
    }
}