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

import com.example.hospitalappointment.dto.DoctorRequest;
import com.example.hospitalappointment.dto.DoctorResponse;
import com.example.hospitalappointment.entity.Doctor;
import com.example.hospitalappointment.service.DoctorService;

import lombok.extern.slf4j.Slf4j;

@RestController
@RequestMapping("/doctors")
@Slf4j
public class DoctorController {

    private final DoctorService doctorService;

    public DoctorController(DoctorService doctorService) {
        this.doctorService = doctorService;
    }

    @GetMapping
    public List<DoctorResponse> getAllDoctors() {

        log.info("Fetching all doctors");

        return doctorService.getAllDoctors()
                .stream()
                .map(this::toResponse)
                .toList();
    }

    @GetMapping("/{id}")
    public DoctorResponse getDoctorById(
            @PathVariable Long id) {

        log.info("Fetching doctor with id: {}", id);

        Doctor doctor = doctorService.getDoctorById(id);

        return toResponse(doctor);
    }

    @PostMapping
    public DoctorResponse addDoctor(
            @RequestBody DoctorRequest request) {

        log.info("Adding new doctor: {}",
                request.getName());

        Doctor doctor = new Doctor(
                null,
                request.getName(),
                request.getSpecialization());

        Doctor savedDoctor = doctorService.addDoctor(doctor);

        log.info("Doctor added successfully with id: {}",
                savedDoctor.getId());

        return toResponse(savedDoctor);
    }

    @PutMapping("/{id}")
    public DoctorResponse updateDoctor(
            @PathVariable Long id,
            @RequestBody DoctorRequest request) {

        log.info("Updating doctor with id: {}", id);

        Doctor doctor = new Doctor(
                id,
                request.getName(),
                request.getSpecialization());

        Doctor updatedDoctor =
                doctorService.updateDoctor(id, doctor);

        log.info("Doctor updated successfully with id: {}",
                id);

        return toResponse(updatedDoctor);
    }

    @DeleteMapping("/{id}")
    public void deleteDoctor(@PathVariable Long id) {

        log.info("Deleting doctor with id: {}", id);

        doctorService.deleteDoctor(id);

        log.info("Doctor deleted successfully with id: {}",
                id);
    }

    private DoctorResponse toResponse(Doctor doctor) {

        return new DoctorResponse(
                doctor.getId(),
                doctor.getName(),
                doctor.getSpecialization());
    }
}