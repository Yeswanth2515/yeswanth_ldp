package com.example.hospitalappointment.service;

import java.util.List;

import org.springframework.stereotype.Service;

import com.example.hospitalappointment.entity.Doctor;
import com.example.hospitalappointment.exception.ResourceNotFoundException;
import com.example.hospitalappointment.repository.DoctorRepository;

import lombok.extern.slf4j.Slf4j;

@Service
@Slf4j
public class DoctorService {

    private final DoctorRepository doctorRepository;

    public DoctorService(DoctorRepository doctorRepository) {
        this.doctorRepository = doctorRepository;
    }

    public List<Doctor> getAllDoctors() {

        log.info("Fetching all doctors from database");

        return doctorRepository.findAll();
    }

    public Doctor getDoctorById(Long id) {

        log.info("Fetching doctor with id: {}", id);

        return doctorRepository.findById(id)
                .orElseThrow(() -> {
                    log.warn("Doctor not found with id: {}", id);

                    return new ResourceNotFoundException(
                            "Doctor not found with id: " + id);
                });
    }

    public Doctor addDoctor(Doctor doctor) {

        log.info("Saving doctor: {}",
                doctor.getName());

        Doctor savedDoctor =
                doctorRepository.save(doctor);

        log.info("Doctor saved with id: {}",
                savedDoctor.getId());

        return savedDoctor;
    }

    public Doctor updateDoctor(
            Long id,
            Doctor doctor) {

        log.info("Updating doctor with id: {}", id);

        Doctor existingDoctor =
                getDoctorById(id);

        existingDoctor.setName(doctor.getName());
        existingDoctor.setSpecialization(
                doctor.getSpecialization());

        Doctor updatedDoctor =
                doctorRepository.save(existingDoctor);

        log.info("Doctor updated successfully with id: {}",
                id);

        return updatedDoctor;
    }

    public void deleteDoctor(Long id) {

        log.info("Deleting doctor with id: {}", id);

        if (!doctorRepository.existsById(id)) {

            log.warn("Doctor not found with id: {}", id);

            throw new ResourceNotFoundException(
                    "Doctor not found with id: " + id);
        }

        doctorRepository.deleteById(id);

        log.info("Doctor deleted successfully with id: {}",
                id);
    }
}