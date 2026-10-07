package com.example.service;

import org.springframework.stereotype.Component;

@Component
public class UPIPaymentGateway implements PaymentGateway {

    @Override
    public void makePayment() {
        System.out.println("UPI payment processing...");
    }
}