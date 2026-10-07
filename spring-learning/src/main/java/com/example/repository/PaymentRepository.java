package com.example.repository;

import jakarta.annotation.PostConstruct;
import jakarta.annotation.PreDestroy;
import org.springframework.stereotype.Repository;
import org.springframework.context.annotation.Scope;

@Repository
@Scope("prototype")
public class PaymentRepository {

    public PaymentRepository() {
        System.out.println("PaymentRepository constructor");
    }

    @PostConstruct
    public void initialize() {
        System.out.println("PaymentRepository initialized");
    }

    public void savePayment() {
        System.out.println("Payment saved to database");
    }

    @PreDestroy
    public void cleanup() {
        System.out.println("PaymentRepository destroyed");
    }
}