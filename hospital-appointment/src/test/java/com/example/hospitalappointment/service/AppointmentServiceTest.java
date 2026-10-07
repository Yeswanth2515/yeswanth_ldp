package com.example.hospitalappointment.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import com.example.hospitalappointment.entity.Appointment;
import com.example.hospitalappointment.exception.ResourceNotFoundException;
import com.example.hospitalappointment.repository.AppointmentRepository;
import com.example.hospitalappointment.repository.DoctorRepository;

@ExtendWith(MockitoExtension.class)
class AppointmentServiceTest {

    @Mock
    private AppointmentRepository appointmentRepository;

    @Mock
    private DoctorRepository doctorRepository;

    @InjectMocks
    private AppointmentService appointmentService;

    private Appointment appointment;

    @BeforeEach
    void setUp() {
        appointment = new Appointment(
                1L,
                "Yeswanth",
                1L,
                LocalDate.of(2026, 9, 25),
                "BOOKED");
    }

    @Test
    void shouldGetAllAppointments() {
        when(appointmentRepository.findAll())
                .thenReturn(List.of(appointment));

        List<Appointment> result =
                appointmentService.getAllAppointments();

        assertEquals(1, result.size());
        assertEquals(
                "Yeswanth",
                result.get(0).getPatientName());

        verify(appointmentRepository).findAll();
    }

    @Test
    void shouldGetAppointmentById() {
        when(appointmentRepository.findById(1L))
                .thenReturn(Optional.of(appointment));

        Appointment result =
                appointmentService.getAppointmentById(1L);

        assertEquals(1L, result.getId());
        assertEquals(
                "Yeswanth",
                result.getPatientName());
        assertEquals(
                "BOOKED",
                result.getStatus());

        verify(appointmentRepository).findById(1L);
    }

    @Test
    void shouldThrowExceptionWhenAppointmentNotFound() {
        when(appointmentRepository.findById(999L))
                .thenReturn(Optional.empty());

        assertThrows(
                ResourceNotFoundException.class,
                () -> appointmentService
                        .getAppointmentById(999L));

        verify(appointmentRepository)
                .findById(999L);
    }

    @Test
    void shouldBookAppointmentWhenDoctorExists() {
        when(doctorRepository.existsById(1L))
                .thenReturn(true);

        when(appointmentRepository.save(appointment))
                .thenReturn(appointment);

        Appointment result =
                appointmentService
                        .bookAppointment(appointment);

        assertEquals("BOOKED", result.getStatus());

        verify(doctorRepository)
                .existsById(1L);

        verify(appointmentRepository)
                .save(appointment);
    }

    @Test
    void shouldThrowExceptionWhenBookingForNonExistingDoctor() {
        when(doctorRepository.existsById(999L))
                .thenReturn(false);

        Appointment newAppointment =
                new Appointment(
                        null,
                        "Rahul",
                        999L,
                        LocalDate.of(2026, 9, 25),
                        null);

        assertThrows(
                ResourceNotFoundException.class,
                () -> appointmentService
                        .bookAppointment(newAppointment));

        verify(doctorRepository)
                .existsById(999L);
    }

    @Test
    void shouldUpdateAppointmentStatus() {
        when(appointmentRepository.findById(1L))
                .thenReturn(Optional.of(appointment));

        when(appointmentRepository.save(appointment))
                .thenReturn(appointment);

        Appointment result =
                appointmentService.updateStatus(
                        1L,
                        "CONFIRMED");

        assertEquals(
                "CONFIRMED",
                result.getStatus());

        verify(appointmentRepository)
                .findById(1L);

        verify(appointmentRepository)
                .save(appointment);
    }

    @Test
    void shouldThrowExceptionWhenUpdatingNonExistingAppointment() {
        when(appointmentRepository.findById(999L))
                .thenReturn(Optional.empty());

        assertThrows(
                ResourceNotFoundException.class,
                () -> appointmentService
                        .updateStatus(
                                999L,
                                "CONFIRMED"));

        verify(appointmentRepository)
                .findById(999L);
    }

    @Test
    void shouldDeleteAppointment() {
        when(appointmentRepository.existsById(1L))
                .thenReturn(true);

        appointmentService.deleteAppointment(1L);

        verify(appointmentRepository)
                .existsById(1L);

        verify(appointmentRepository)
                .deleteById(1L);
    }

    @Test
    void shouldThrowExceptionWhenDeletingNonExistingAppointment() {
        when(appointmentRepository.existsById(999L))
                .thenReturn(false);

        assertThrows(
                ResourceNotFoundException.class,
                () -> appointmentService
                        .deleteAppointment(999L));

        verify(appointmentRepository)
                .existsById(999L);
    }

    @Test
    void shouldGetAppointmentsByDoctorId() {
        when(doctorRepository.existsById(1L))
                .thenReturn(true);

        when(appointmentRepository.findByDoctorId(1L))
                .thenReturn(List.of(appointment));

        List<Appointment> result =
                appointmentService
                        .getAppointmentsByDoctorId(1L);

        assertEquals(1, result.size());
        assertEquals(
                "Yeswanth",
                result.get(0).getPatientName());
        assertEquals(
                1L,
                result.get(0).getDoctorId());

        verify(doctorRepository)
                .existsById(1L);

        verify(appointmentRepository)
                .findByDoctorId(1L);
    }

    @Test
    void shouldThrowExceptionWhenDoctorNotFoundForAppointments() {
        when(doctorRepository.existsById(999L))
                .thenReturn(false);

        assertThrows(
                ResourceNotFoundException.class,
                () -> appointmentService
                        .getAppointmentsByDoctorId(999L));

        verify(doctorRepository)
                .existsById(999L);
    }
}