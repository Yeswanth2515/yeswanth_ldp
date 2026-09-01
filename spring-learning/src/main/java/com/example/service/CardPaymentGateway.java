package com.example.service;

import org.springframework.stereotype.Component;
import org.springframework.context.annotation.Primary;
@Component
@Primary
public class CardPaymentGateway implements PaymentGateway {

    @Override
    public void makePayment() {
        System.out.println("Card payment processing...");
    }
}