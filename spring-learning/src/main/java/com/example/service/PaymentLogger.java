package com.example.service;

import org.springframework.stereotype.Component;

@Component
public class PaymentLogger {
    public void log(String message){
        System.out.println("LOG: "+message);
    }
}
