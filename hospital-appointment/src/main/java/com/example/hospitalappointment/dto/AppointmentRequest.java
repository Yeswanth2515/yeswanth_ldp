package com.example.hospitalappointment.dto;

import java.time.LocalDate;

import lombok.Getter;
import lombok.NoArgsConstructor;

@Getter
@NoArgsConstructor
public class AppointmentRequest {

    private String patientName;
    private Long doctorId;
    private LocalDate appointmentDate;
    private String status;
}