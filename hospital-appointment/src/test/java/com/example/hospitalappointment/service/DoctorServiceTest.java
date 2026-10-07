package com.example.hospitalappointment.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.List;
import java.util.Optional;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import com.example.hospitalappointment.entity.Doctor;
import com.example.hospitalappointment.exception.ResourceNotFoundException;
import com.example.hospitalappointment.repository.DoctorRepository;

@ExtendWith(MockitoExtension.class)
class DoctorServiceTest {

    @Mock
    private DoctorRepository doctorRepository;

    @InjectMocks
    private DoctorService doctorService;

    private Doctor doctor;

    @BeforeEach
    void setUp() {
        doctor = new Doctor(
                1L,
                "Dr. Rajesh",
                "Cardiologist");
    }

    @Test
    void shouldGetAllDoctors() {

        when(doctorRepository.findAll())
                .thenReturn(List.of(doctor));

        List<Doctor> result = doctorService.getAllDoctors();

        assertEquals(1, result.size());
        assertEquals("Dr. Rajesh", result.get(0).getName());

        verify(doctorRepository).findAll();
    }

    @Test
    void shouldGetDoctorById() {

        when(doctorRepository.findById(1L))
                .thenReturn(Optional.of(doctor));

        Doctor result = doctorService.getDoctorById(1L);

        assertEquals(1L, result.getId());
        assertEquals("Dr. Rajesh", result.getName());
        assertEquals("Cardiologist", result.getSpecialization());

        verify(doctorRepository).findById(1L);
    }

    @Test
    void shouldThrowExceptionWhenDoctorNotFound() {

        when(doctorRepository.findById(999L))
                .thenReturn(Optional.empty());

        assertThrows(
                ResourceNotFoundException.class,
                () -> doctorService.getDoctorById(999L));

        verify(doctorRepository).findById(999L);
    }

    @Test
    void shouldAddDoctor() {

        when(doctorRepository.save(doctor))
                .thenReturn(doctor);

        Doctor result = doctorService.addDoctor(doctor);

        assertEquals(doctor, result);

        verify(doctorRepository).save(doctor);
    }

    @Test
    void shouldUpdateDoctor() {

        Doctor updatedDoctor = new Doctor(
                null,
                "Dr. Rajesh Kumar",
                "Neurologist");

        when(doctorRepository.findById(1L))
                .thenReturn(Optional.of(doctor));

        when(doctorRepository.save(doctor))
                .thenReturn(doctor);

        Doctor result = doctorService.updateDoctor(
                1L,
                updatedDoctor);

        assertEquals("Dr. Rajesh Kumar", result.getName());
        assertEquals("Neurologist", result.getSpecialization());

        verify(doctorRepository).findById(1L);
        verify(doctorRepository).save(doctor);
    }

    @Test
    void shouldThrowExceptionWhenUpdatingNonExistingDoctor() {

        Doctor updatedDoctor = new Doctor(
                null,
                "Dr. New",
                "Dermatologist");

        when(doctorRepository.findById(999L))
                .thenReturn(Optional.empty());

        assertThrows(
                ResourceNotFoundException.class,
                () -> doctorService.updateDoctor(
                        999L,
                        updatedDoctor));

        verify(doctorRepository).findById(999L);
    }

    @Test
    void shouldDeleteDoctor() {

        when(doctorRepository.existsById(1L))
                .thenReturn(true);

        doctorService.deleteDoctor(1L);

        verify(doctorRepository).existsById(1L);
        verify(doctorRepository).deleteById(1L);
    }

    @Test
    void shouldThrowExceptionWhenDeletingNonExistingDoctor() {

        when(doctorRepository.existsById(999L))
                .thenReturn(false);

        assertThrows(
                ResourceNotFoundException.class,
                () -> doctorService.deleteDoctor(999L));

        verify(doctorRepository).existsById(999L);
    }
}