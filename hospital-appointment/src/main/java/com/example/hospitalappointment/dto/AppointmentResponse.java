package com.example.hospitalappointment.dto;

import java.time.LocalDate;

import lombok.AllArgsConstructor;
import lombok.Getter;

@Getter
@AllArgsConstructor
public class AppointmentResponse {

    private Long id;
    private String patientName;
    private Long doctorId;
    private LocalDate appointmentDate;
    private String status;
}