package com.example.service;

import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.stereotype.Service;

import com.example.repository.PaymentRepository;

@Service
public class PaymentService {

    private final PaymentGateway paymentGateway;
    private final PaymentLogger paymentLogger;
    private final PaymentRepository paymentRepository;

    public PaymentService(
            @Qualifier("UPIPaymentGateway") PaymentGateway paymentGateway,
            PaymentLogger paymentLogger,
            PaymentRepository paymentRepository) {

        this.paymentGateway = paymentGateway;
        this.paymentLogger = paymentLogger;
        this.paymentRepository = paymentRepository;
    }

    public void processPayment() {

        paymentLogger.log("Processing payment...");
        paymentRepository.savePayment();
        paymentGateway.makePayment();
        paymentLogger.log("Payment Completed");
        System.out.println("Payment processed successfully");
    }
}


/*
     * ============================================================
     * SETTER INJECTION EXAMPLE
     * ============================================================
     *
     * @Autowired
     * public void setPaymentGateway(
     *         @Qualifier("UPIPaymentGateway")
     *         PaymentGateway paymentGateway) {
     *
     *     this.paymentGateway = paymentGateway;
     * }
     *
     * @Autowired
     * public void setPaymentLogger(PaymentLogger paymentLogger) {
     *
     *     this.paymentLogger = paymentLogger;
     * }
     */


    /*
     * ============================================================
     * FIELD INJECTION EXAMPLE
     * ============================================================
     *
     * @Autowired
     * @Qualifier("UPIPaymentGateway")
     * private PaymentGateway paymentGateway;
     *
     * @Autowired
     * private PaymentLogger paymentLogger;
     */
