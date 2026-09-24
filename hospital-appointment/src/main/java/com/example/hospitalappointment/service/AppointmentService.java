package com.example.hospitalappointment.service;

import java.util.List;

import org.springframework.stereotype.Service;

import com.example.hospitalappointment.entity.Appointment;
import com.example.hospitalappointment.exception.ResourceNotFoundException;
import com.example.hospitalappointment.repository.AppointmentRepository;
import com.example.hospitalappointment.repository.DoctorRepository;

import lombok.extern.slf4j.Slf4j;

@Service
@Slf4j
public class AppointmentService {

    private final AppointmentRepository appointmentRepository;
    private final DoctorRepository doctorRepository;

    public AppointmentService(
            AppointmentRepository appointmentRepository,
            DoctorRepository doctorRepository) {

        this.appointmentRepository = appointmentRepository;
        this.doctorRepository = doctorRepository;
    }

    public List<Appointment> getAllAppointments() {

        log.info("Fetching all appointments from database");

        return appointmentRepository.findAll();
    }

    public Appointment getAppointmentById(Long id) {

        log.info("Fetching appointment with id: {}", id);

        return appointmentRepository.findById(id)
                .orElseThrow(() -> {
                    log.warn(
                            "Appointment not found with id: {}",
                            id);

                    return new ResourceNotFoundException(
                            "Appointment not found with id: " + id);
                });
    }

    public Appointment bookAppointment(
            Appointment appointment) {

        log.info(
                "Booking appointment for patient: {}",
                appointment.getPatientName());

        Long doctorId = appointment.getDoctorId();

        if (!doctorRepository.existsById(doctorId)) {

            log.warn(
                    "Doctor not found with id: {}",
                    doctorId);

            throw new ResourceNotFoundException(
                    "Doctor not found with id: " + doctorId);
        }

        Appointment savedAppointment =
                appointmentRepository.save(appointment);

        log.info(
                "Appointment booked with id: {}",
                savedAppointment.getId());

        return savedAppointment;
    }

    public Appointment updateStatus(
            Long id,
            String status) {

        log.info(
                "Updating appointment status for id: {}",
                id);

        Appointment appointment =
                getAppointmentById(id);

        appointment.setStatus(status);

        Appointment updatedAppointment =
                appointmentRepository.save(appointment);

        log.info(
                "Appointment status updated for id: {}",
                id);

        return updatedAppointment;
    }

    public void deleteAppointment(Long id) {

        log.info(
                "Deleting appointment with id: {}",
                id);

        if (!appointmentRepository.existsById(id)) {

            log.warn(
                    "Appointment not found with id: {}",
                    id);

            throw new ResourceNotFoundException(
                    "Appointment not found with id: " + id);
        }

        appointmentRepository.deleteById(id);

        log.info(
                "Appointment deleted successfully with id: {}",
                id);
    }

    public List<Appointment> getAppointmentsByDoctorId(
            Long doctorId) {

        log.info(
                "Fetching appointments for doctor id: {}",
                doctorId);

        if (!doctorRepository.existsById(doctorId)) {

            log.warn(
                    "Doctor not found with id: {}",
                    doctorId);

            throw new ResourceNotFoundException(
                    "Doctor not found with id: " + doctorId);
        }

        return appointmentRepository
                .findByDoctorId(doctorId);
    }
}