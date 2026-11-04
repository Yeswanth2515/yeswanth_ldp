package model;

import java.math.BigDecimal;

public class Doctor {
    private final String id;
    private final String name;
    private final String specialization;
    private final BigDecimal consultationFee;

    public Doctor(String id, String name, String specialization,
                  BigDecimal consultationFee) {
        this.id = id;
        this.name = name;
        this.specialization = specialization;
        this.consultationFee = consultationFee;
    }

    public String getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public String getSpecialization() {
        return specialization;
    }

    public BigDecimal getConsultationFee() {
        return consultationFee;
    }
}