package com.example.hospitalappointment.controller;

import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.example.hospitalappointment.dto.AppointmentRequest;
import com.example.hospitalappointment.dto.AppointmentResponse;
import com.example.hospitalappointment.entity.Appointment;
import com.example.hospitalappointment.service.AppointmentService;

@RestController
@RequestMapping("/appointments")
public class AppointmentController {

    private final AppointmentService appointmentService;

    public AppointmentController(
            AppointmentService appointmentService) {

        this.appointmentService = appointmentService;
    }

    @GetMapping
    public List<AppointmentResponse> getAllAppointments() {

        return appointmentService.getAllAppointments()
                .stream()
                .map(this::toResponse)
                .toList();
    }

    @GetMapping("/{id}")
    public AppointmentResponse getAppointmentById(
            @PathVariable Long id) {

        Appointment appointment =
                appointmentService.getAppointmentById(id);

        return toResponse(appointment);
    }

@PostMapping
public AppointmentResponse bookAppointment(
        @RequestBody AppointmentRequest request) {

    Appointment appointment = new Appointment(
            null,
            request.getPatientName(),
            request.getDoctorId(),
            request.getAppointmentDate(),
            request.getStatus());

    Appointment savedAppointment =
            appointmentService.bookAppointment(appointment);

    return toResponse(savedAppointment);
}

    @PutMapping("/{id}/status")
    public AppointmentResponse updateStatus(
            @PathVariable Long id,
            @RequestBody String status) {

        Appointment updatedAppointment =
                appointmentService.updateStatus(id, status);

        return toResponse(updatedAppointment);
    }

    @DeleteMapping("/{id}")
    public void deleteAppointment(
            @PathVariable Long id) {

        appointmentService.deleteAppointment(id);
    }

    @GetMapping("/doctor/{doctorId}")
    public List<AppointmentResponse> getAppointmentsByDoctorId(
            @PathVariable Long doctorId) {

        return appointmentService
                .getAppointmentsByDoctorId(doctorId)
                .stream()
                .map(this::toResponse)
                .toList();
    }

    private AppointmentResponse toResponse(
            Appointment appointment) {

        return new AppointmentResponse(
                appointment.getId(),
                appointment.getPatientName(),
                appointment.getDoctorId(),
                appointment.getAppointmentDate(),
                appointment.getStatus());
    }
}